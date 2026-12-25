"""Render a moving meme (mp4) from a JSON scene.

Usage: python3 animate.py scene.json out.mp4
Paths in the scene are relative to the scene file. Needs Pillow and ffmpeg
(system ffmpeg, or `pip install imageio-ffmpeg`).

Scene keys (all optional except duration):
  size [w,h] (default 1080x1920), fps (30), duration (seconds)
  background: {"image": path, "kenburns": 1.08} or {"color": "#fff"}
  layers: [{"image", "x", "y" (centre), "w", "rotate", "start", "end",
            "enter": pop|slide-left|slide-right|slide-up|drop|fade|none,
            "idle": wobble|bounce|float|shake|none}]
  texts:  [{"text", "x", "y" (centre), "w" (wrap width), "size", "start", "end",
            "style": caption|meme|neon|bubble-grey|bubble-blue|plain,
            "color", "enter": pop|type|fade|none, "align": center|left|right}]
  punch:  {"at": seconds, "zoom": 1.12, "shake": true}  (camera hit on the punchline)
"""
import json, math, os, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")


def font(kind, size):
    kind = "bubble" if kind.startswith("bubble") or kind == "plain" else kind
    return ImageFont.truetype(os.path.join(FONTS, kind + ".ttf"), size)


def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def back(t):
    t = max(0.0, min(1.0, t))
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def wrap(draw, text, f, width):
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            test = (line + " " + word).strip()
            if draw.textlength(test, font=f) <= width or not line:
                line = test
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def render_text(t, visible_chars=None):
    style = t.get("style", "caption")
    size = t.get("size", 70)
    f = font(style, size)
    text = t["text"] if visible_chars is None else t["text"][:visible_chars]
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    w = t.get("w", 960)
    lines = wrap(probe, t["text"], f, w - (60 if style.startswith("bubble") else 0))
    shown, left = [], len(text)
    for l in lines:
        if left <= 0:
            break
        shown.append(l[:left])
        left -= len(l) + 1
    lh = int(size * 1.18)
    tw = max(probe.textlength(l, font=f) for l in lines)
    pad = 30 if style.startswith("bubble") else 16
    W, H = int(tw + pad * 2), int(lh * len(lines) + pad * 2)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if style.startswith("bubble"):
        bg = (233, 233, 235, 255) if style == "bubble-grey" else (47, 140, 255, 255)
        d.rounded_rectangle([0, 0, W - 1, H - 1], radius=min(44, H // 2), fill=bg)
        fill = (0, 0, 0) if style == "bubble-grey" else (255, 255, 255)
    else:
        fill = t.get("color", {"caption": "#111111", "meme": "#ffffff", "neon": "#39ff14", "plain": "#111111",
                               "soft": "#ffffff", "serif": "#ffffff"}.get(style, "#111"))
    align = t.get("align", "left" if style.startswith("bubble") else "center")
    for i, l in enumerate(shown):
        lw = d.textlength(lines[i], font=f)
        x = pad if align == "left" else (W - lw) / 2 if align == "center" else W - pad - lw
        y = pad + i * lh
        if style == "meme":
            d.text((x, y), l, font=f, fill=fill, stroke_width=max(3, size // 12), stroke_fill="black")
        elif style in ("soft", "serif"):
            d.text((x + 2, y + 3), l, font=f, fill=(0, 0, 0, 110))
            d.text((x, y), l, font=f, fill=fill)
        elif style == "caption" and t.get("outline"):
            d.text((x, y), l, font=f, fill=fill, stroke_width=max(3, size // 14), stroke_fill=t["outline"])
        else:
            d.text((x, y), l, font=f, fill=fill)
    return im


def place(canvas, im, cx, cy, scale=1.0, angle=0.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01:
        return
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if angle:
        im = im.rotate(angle, expand=True, resample=Image.BICUBIC)
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im.putalpha(a)
    canvas.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def motion(item, t, W, H):
    """Return (dx, dy, scale, angle, alpha) for an item at time t."""
    start = item.get("start", 0.0)
    if t < start or t > item.get("end", 1e9):
        return None
    k = t - start
    dx = dy = 0.0
    scale, angle, alpha = 1.0, float(item.get("rotate", 0)), 1.0
    enter = item.get("enter", "pop")
    p = min(1.0, k / 0.35)
    if enter == "pop":
        scale = back(p)
    elif enter == "slide-left":
        dx = -(1 - ease(p)) * W
    elif enter == "slide-right":
        dx = (1 - ease(p)) * W
    elif enter == "slide-up":
        dy = (1 - ease(p)) * H * 0.6
    elif enter == "drop":
        dy = -(1 - back(p)) * H * 0.5
    elif enter == "fade":
        alpha = ease(p)
    idle = item.get("idle", "none")
    if idle == "wobble":
        angle += 4 * math.sin(k * 6)
    elif idle == "bounce":
        dy -= abs(math.sin(k * 5)) * 22
    elif idle == "float":
        dy += 12 * math.sin(k * 2.2)
    elif idle == "shake":
        dx += 7 * math.sin(k * 47)
        dy += 5 * math.cos(k * 39)
    return dx, dy, scale, angle, alpha


def main(scene_path, out_path):
    base = os.path.dirname(os.path.abspath(scene_path))
    s = json.load(open(scene_path))
    W, H = s.get("size", [1080, 1920])
    fps, dur = s.get("fps", 30), s["duration"]
    rel = lambda p: p if os.path.isabs(p) else os.path.join(base, p)

    bg_spec = s.get("background", {"color": "#ffffff"})
    if "image" in bg_spec:
        src = Image.open(rel(bg_spec["image"])).convert("RGB")
        r = max(W / src.width, H / src.height)
        bg = src.resize((int(src.width * r) + 1, int(src.height * r) + 1), Image.LANCZOS)
        bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    else:
        bg = Image.new("RGB", (W, H), bg_spec.get("color", "#ffffff"))
    kb = bg_spec.get("kenburns", 1.0)

    layers = []
    for L in s.get("layers", []):
        im = Image.open(rel(L["image"])).convert("RGBA")
        if "w" in L:
            im = im.resize((int(L["w"]), int(im.height * L["w"] / im.width)), Image.LANCZOS)
        layers.append((L, im))
    texts = [(T, None) for T in s.get("texts", [])]
    punch = s.get("punch")

    cmd = [ffmpeg(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(fps), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(int(dur * fps)):
        t = n / fps
        z = 1 + (kb - 1) * (t / dur)
        frame = bg.resize((int(W * z), int(H * z)), Image.BILINEAR).crop(
            (int((W * z - W) / 2), int((H * z - H) / 2), int((W * z - W) / 2) + W, int((H * z - H) / 2) + H)).convert("RGBA")
        for L, im in layers:
            m = motion(L, t, W, H)
            if m:
                dx, dy, sc, ang, al = m
                place(frame, im, L["x"] + dx, L["y"] + dy, sc, ang, al)
        for T, _ in texts:
            m = motion(T, t, W, H) if T.get("enter", "pop") != "type" else (
                (0, 0, 1, 0, 1) if T.get("start", 0) <= t <= T.get("end", 1e9) else None)
            if not m:
                continue
            chars = None
            if T.get("enter") == "type":
                chars = int((t - T.get("start", 0)) * T.get("cps", 28))
            im = render_text(T, chars)
            dx, dy, sc, ang, al = m
            place(frame, im, T["x"] + dx, T["y"] + dy, sc, ang, al)
        if punch and t >= punch["at"]:
            k = t - punch["at"]
            pz = 1 + (punch.get("zoom", 1.12) - 1) * ease(k / 0.15) * (1 - 0.4 * ease((k - 0.15) / 0.5))
            frame = frame.resize((int(W * pz), int(H * pz)), Image.BILINEAR)
            ox = (frame.width - W) / 2 + (14 * math.sin(k * 60) * max(0, 1 - k / 0.4) if punch.get("shake", True) else 0)
            oy = (frame.height - H) / 2
            frame = frame.crop((int(ox), int(oy), int(ox) + W, int(oy) + H))
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close()
    proc.wait()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
