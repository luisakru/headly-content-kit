# What Lu wants: read this before every post

> **STOP. READ FIRST (overrides the prompt's "PICK TODAY'S POST" and the IDEA BACKLOG dates):**
> 1. List every post already made: `cd /home/user/headly-content-refs && git fetch -q origin '+refs/heads/*:refs/remotes/origin/*' && git branch -r | grep post-` and read the title of each post.md on those branches.
> 2. NEVER make a post whose topic or title was already made, even if the backlog has a dated entry for today. A dated backlog entry is only a suggestion, and only if not made yet. If Lu re-runs the task on the same day, make a COMPLETELY different post (different topic, format, characters).
> 3. Pick the format with the FORMAT ROTATION below, not with FUNNY/INFO/APP.

> **IMPORTANT (overrides the prompt): Berlin is only the vibe, not the topic.** At most 1 in 10 posts is about Berlin, clubs, techno or Berghain. Most posts are universal migraine life that everyone gets: office, family dinner, Christmas, wedding, date, brunch, gym, holiday, flight, festival, birthday party, group chat, doctor's waiting room, pharmacy. Backgrounds are just fitting real places, not Berlin landmarks. Captions and hashtags without 'Berlin' by default.

Reference: the Instagram account @dangarten (Berlin). Lu shared 14 of his slides. They are described here because his images use celebrities and film stills, which we never use; we rebuild the same *mechanics* with the characters in this repo.

## FORMAT ROTATION AND NO REPEATS (overrides the prompt's post types, 2026-12-24)

Lu: "the schedule always makes the same posts". So:

1. **Check history first.** Run `cd /home/user/headly-content-refs && git fetch -q origin '+refs/heads/*:refs/remotes/origin/*' && for b in $(git branch -r | grep post-); do git show $b:$(git ls-tree -r --name-only $b | grep post.md | tail -1) | head -6; done` and read the last 7 posts.
2. **Pick today's format by rotation** (`day of year % 7`), skip forward if it was used in the last 3 posts:
   0. single-image meme, MOVING (old painting / doll / pet / person on floor + one line)
   1. classic meme template from `meme-templates/`, MOVING (panels pop in one by one)
   2. selfie + neon one-liner carousel/reel (use Lu's photos when `lu-photos/` exists in the refs repo, else skip to 3)
   3. label collage (funk style: one scene, everyone labelled "Name (age) status")
   4. shareable list: bingo card, tier list, "which one are you", "tag the friend who"
   5. kit collage mini-soap with bubbles (max once a week)
   6. APP post (max once a week)
3. **Never reuse** a kit character, background or meme template that appeared in the last 7 posts. The pug, the yellow diva and the hat girl are tired: don't use them before 2027-01-07.
4. Never the timeline-soap structure ("18:00 … 19:45 … 21:00") twice in a row.

## Moving memes: tools/animate.py

Every reel MOVES now, no static slideshows. Use `tools/animate.py` from this repo (fonts bundled, needs Pillow + ffmpeg): describe the scene in JSON, it renders the mp4. Example: `examples/moving/big-light.json` → `big-light.mp4`.
Available motion: layers enter with pop / slide-left / slide-right / slide-up / drop / fade and idle with wobble / bounce / float / shake; texts enter with pop / type (typewriter) / fade, styles caption / meme (Anton, white with black outline) / neon / bubble-grey / bubble-blue; background slow zoom (`kenburns`); `punch` = zoom hit + shake on the punchline.
Recipe: hook text types in (0–1.5 s) → character slides/pops in → punchline object drops with a punch (around 3 s) → hold 2–3 s. 6–9 s total. For meme templates: template as background, labels pop in one by one, punch on the last one. Check 3 frames (start, punch, end) before sending.

## Our own numbers (2026-12-24)

Reel views: Christmas bingo 143 · gift guide 109 · first intro reel 99 · doctor/APP reel 27 · beige reel 20 · "my migraine app has opinions" 16.
→ Posts people want to **send to a friend** win (bingo, seasonal list). Posts about the app flop. So: max 1 in 7 posts is about the app. Everything else is relatable, shareable and seasonal, with no app mention except the bio link. More "send this to …" formats: bingo cards, "tag the friend who…", "which one are you", tier lists, "normal Christmas table" label collages (see `lu-likes/README.md`).

## MOST IMPORTANT (2026-12-24): simple single-image memes

Lu's favourites (look at every image in `/home/user/headly-content-refs/lu-likes/` first) are all **one image + one line**. Our multi-slide soaps are too complicated. From now on at least every second post is exactly that: one strong image that does the acting + one short line, as a 6–8 s reel (image held, slow zoom, text appears) and also as a single post.

Image sources that work and are safe to post:
- **Old paintings** (public domain, free to use): fainting women, dramatic poses, someone lying on a sofa → "the day after I pretend to function like a normal person".
- **Doll photos** with dramatic faces, **cursed pet photos** (cat in bed next to blisters), **a person flat on the floor** (stock/CC0 or Lu's own clip).
- Kit characters + meme templates from the refs repo.
Lines: glam self-irony ("hot girls get constant migraines") or a tiny relatable truth ("me when the big light is on"). No explanation, no CTA on these, just the joke.

## Reel formats that work right now (research 2026-12-22)

What gets views in migraine reels Lu follows: a hook that is a list or hot take ("13 migraine facts that would put non-migraine people in a coma": 417K), a real moving clip with one text line ("how bad is your migraine?" + me lying on the couch), "POV: your migraine", reacting to something. Static info slides get far less. So: prefer **real short video clips** (stock video or Lu's own phone clips, no face needed) with one bold line, 5–9 s, over slideshows. If slides, max 4 and fast.

Formats to use (our versions; never use celebrity or film footage, only the format or the sound idea):
- **Migraine Wrapped 2026** (until early Jan): Wrapped-style slides: "top location: the room next to the party", "most played: the fridge hum", "your migraine personality: the comeback girl".
- **"Sorry I can't today, I'm SO busy"** + a calendar screenshot: 9:00 wake up with migraine, 9:05 take triptan, 10:30 back, 11:00 brunch like nothing happened.
- **"How bad is your migraine?"** text on top, then a clip of someone flat on a sofa/floor, label "me".
- **"Me 15 minutes before the migraine"**: a clip of someone weirdly overexcited or too productive.
- **Copy-the-elf / floor flop**: "how I land in bed when the aura starts".
- **"Locked in"**: "me locked in on finding the darkest room at the party".
- **"December really said…"**: December = 6 parties, 3 family dinners, 1 migraine per event.
- **NYE**: "23:58 lying in the bathroom / 00:03 triptan kicked in / 00:04 'happy new year!!'".
- **"Why would I deceive you?" sound**: "it's just a little headache, I'm fine" while wearing sunglasses inside.
- **Hot take hook**: "Unpopular opinion: leaving the party early is a flex."

## Classic memes: use the real templates

The original templates are in the private refs repo: `/home/user/headly-content-refs/meme-templates/` (28 classics, with panel layouts, migraine ideas and rules in its README.md). Read that README and use the templates directly in FUNNY and INFO posts. In APP posts (app CTA), rebuild the layout with kit characters instead. Ideas:

- **They don't know** (one person alone in the corner of a party): "they don't know I have a triptan in my bag and 40 minutes of patience"
- **No / Yes, two panels** (a character turning away, then pointing): no "just push through it" / yes "dark room, triptan, back before dessert"
- **Distracted boyfriend** (a person looks back at something new): me → the dark room next door, while the party looks offended
- **Two buttons, sweating**: "stay till 3am" / "be a functioning human tomorrow"
- **Woman yelling at the cat** (side-eye-kitten!): friends "COME OUT TONIGHT" / me in sunglasses at the table
- **Expanding brain, 4 levels**: drink water → dark room → triptan + ice pack → leave without saying bye, come back looking fabulous
- **This is fine** (calm in chaos): me at brunch smiling while the aura starts
- **Plan, 4 panels**: go to the wedding → dance → aura → aura (same image twice)
- **Two identical people pointing at each other**: me and the coworker who also wears sunglasses indoors
- **"Is this a …?"** (pointing at something flying): "is this a migraine?" at the flickering office light
- **Starter pack** (collage of kit objects on white): migraine girlie starter pack: sunglasses, earplugs, ice pack, espresso, triptan blister, an excuse text
- **Expectation vs reality**, **Nobody: / Me:**, **Tell me you have migraine without telling me**, **Tier list** (best places to have a migraine: hotel bathroom S, family Christmas D), **Weather forecast** (migraine forecast: 80% chance of leaving early)

As a reel: one panel per 1–1.5 s with a zoom or pop-in, then the punchline frame held 2 s.

## Lu's own clips (when they exist)

If `clips/` exists in this repo, prefer a real clip from there (no face, 3–5 s) with one bold text line on top over any slideshow.

## Backgrounds: use these first (saves the slow photo search)

`backgrounds/` in this repo (all CC0, 1600 px, sources in README.md): waiting-room, wedding, bedroom, pharmacy, airplane, brunch-table, festival-crowd, subway-platform, street-night, birthday-table, restaurant-empty, restaurant-busy, fancy-venue, bar-drinks, office-desk, office-white, living-room, living-room-cozy (all .jpg). Download with curl from the raw URL. Only search for a new photo if none fits; then free Unsplash photos work via `https://unsplash.com/s/photos/<query>?license=free` (WebFetch) and direct download from images.unsplash.com. Wikimedia often blocks.

## The 14 reference slides (described)

1. **"Was geht Silvester?"**: a Y2K blonde in a white puffer with fur hood, oversized white sunglasses, hands on hips, roughly cut out and pasted onto a real Berlin S-Bahn platform. One blue iMessage bubble next to her head. That's it.
2. **Same girl, rainy Berlin street at Rosenthaler Platz**, grey bubble: "Mach mal ne WhatsApp-Gruppe, aber ohne die Sabse". She is a recurring character.
3. **"Me and the girls: 'We are not nosy at all' / Also us:"**: four women at a table, all side-eyeing in different directions, cut out into a real Berlin department-store food floor.
4. **"KaDeWe is a spectrum"**: white background, one long arrow across the middle. Top end: a glam face, oyster, chauffeur car, champagne, luxury bag, grey bubble "I know the owners". Bottom end: a bleached-hair face, the same oyster, Lime bike, ankle boots, blue bubble "I know the bouncers". Objects are cut out, scattered, no grid.
5. **"Heard you're having a dinner"**: white band on top with a bold italic quote; below, a huge close-up face with a knowing, slightly smug look filling the frame. The face IS the punchline.
6. **"Same as always?"**: the same face again, new quote. Reusing a face makes it a running gag.
7. **"Abort. He's a DJ at [bar] and trades crypto"**: girl on a flip phone, nervous bite-the-lip face, cut into a red graffiti club bathroom.
8. **"Leaving the testing center like"**: four women strutting toward the camera, full confidence.
9. **"Why should I get tested? My Jonas is such a loyal soul"**: plain portrait on white, naive look. The quote does the work.
10. **No text**: a woman in a pink dress and sunglasses with a plaster on her arm strutting out of a real clinic room. Visual punchline only.
11. **"Hallöchen"**: six cut-out heads on mismatched bodies in a real Berlin waiting room. Absurd, cheap, funny.
12. **"4 types of headaches"**: the classic head diagram; the 4th head is fully red: "Any plans for New Year's Eve".
13. **"Guten Tag. We'd like to get tested"**: three girls in front of a lit U-Bahn entrance at night.
14. **A loud friend quote in caps on white, then a scene photo** with a small grey bubble: "Um... could you be a little quieter, please?"

## The mechanics (copy these, not the images)

- **One carousel/reel = one mini soap**: the gang plans something → goes somewhere → reaction → reveal. Slides follow each other like scenes.
- **One joke per slide.** Text is a quote someone would really say (in "quotes") or a short iMessage bubble. Never an explanation, never a lesson.
- **Faces act.** Side-eye, smug, nervous, naive, strutting. Choose the face first.
- **Specific places, not generic ones**: a real-looking office kitchen, the family dinner table, a wedding dancefloor, a pharmacy counter, the neurologist's waiting room, a plane seat. Specific beats generic, but it doesn't have to be Berlin.
- **Cheap cut-outs** pasted on full-bleed photos, visible edges, sizes slightly off. Same characters again and again, like a cast.
- **Layouts**: (a) full-bleed photo + cut-out + 1-2 bubbles; (b) white band with bold italic quote on top + big face below; (c) white background "X is a spectrum" with scattered objects; (d) caption on top of a photo.
- Text: Arimo Bold Italic, black on white or white with a thin dark outline on photos. iMessage bubbles grey (#e9e9eb, black text) and blue (#2f8cff, white text).

## Our version: migraine

The feeling: migraine can be easy. You lie in the room next door while they party, the triptan kicks in, you're back. Our gang treats migraine like gossip, not like a disease.

Translate his mechanics, e.g.:
- Blue bubble "Who's coming tonight?" → grey bubble "only if there's a dark room" (see `examples/good-hat-sunglasses-bubbles.png`).
- "Neurologist waiting room": the whole cast in a real waiting room, "Hallöchen".
- "Triptans are a spectrum": glam end vs. Späti end.
- "Leaving the dark room like": taken already, but that energy.

## Never (Lu rejected these)

- The clean beige Headly style with the cute brain drawing for FUNNY or INFO posts. Ever.
- Slogans and self-help lines ("migraine but make it Berlin", "I built an app for the worst version of me", "usually back after the triptan").
- Lists of facts without faces. Explaining the joke.
- Hook about a setting the slides aren't about (the 'dancefloor at 3am' hook on a facts post). Keep the hook general or match it.
- Cute-clever phrasing like 'my senses doing a group project'. Plainer is cooler: 'wait. SMELL??'
- A fact the viewer can't get in 1 second (the 'track 10, still as loud' slide confused Lu). Use an everyday picture everyone knows and say the fact plainly.
- Inventing scenes from Lu's life that aren't in LU'S STORY (e.g. 'the brunch I left at 11').
