# Pichaq: retrospective (Dec 26, 2026)

**Final film:** `examples/pichaq_film_small.mp4` (small copy), 3:12.6. The original is 1080p.

> Folder names below refer to the original project folder, which is not in this repository. The parts worth learning from are in `examples/`.

## The short version

1. **The best clip was already storyboarded.** Clip 10, the 40s ending Omar called "what I wanted", was made from 5 finished scene stills in story order plus 4 character cards. It worked on the first draft. No other clip had a board like that.
2. **Most of the Dreamina video spend was thrown away, about 69%. In Kling it was about 18%.** Kling also got better inputs, so not all of that gap is the model.
3. **None of the 31 keyframes appears in the film.** The character cards, location plates and late scene stills did the work.
4. **Two causes kept coming back in rejected clips:** something important was only in the prompt and not in the picture, or too much story was packed into one clip.

**Next time:** finish the story and storyboard first, turn the board into finished stills, draft in Kling at 480p, and pay for HD once per approved draft.

## How this was checked

- **Kling:** its own credit ledger. It balances exactly: 3,756 in, 2,745 spent, 1,011 left.
- **Dreamina:** credit totals and the list of 89 sessions. It shows no per-clip ledger, so clip costs are **estimates** at 13 credits per second, the rate seen in three known charges. The 2K upscales on Clips 4 and 5, and any on rejected clips, are not counted.
- **Images:** every image in the project folders was compared with the finished film by software, then the 40 closest keyframe and plate matches were checked by eye.
- **Not checked:** how anything sounds. Claude can't hear audio.

## What the money bought

| | Used in the film | Drafts behind those clips | Rejected | Total |
|---|---|---|---|---|
| **Kling** (credits) | 1,785 | 476 | 484 (18%) | 2,745 |
| **Dreamina video** (estimate) | 975, including one 5s test | | 2,132 (69%) | 3,107 |

- **A missed saving:** the Dreamina plan includes unlimited Seedream 5.0 Flash images at 1.5K. The keyframes were made on the paid model at 12 credits each, about 372 in total. Flash quality is untested.

## Where each part of the film came from

| Clip | Made with | What went in | Rejected before it |
|---|---|---|---|
| 1, 2 | Seedance 2.0, 720p | Character cards, location plates | None (one 5s test) |
| 3 | Seedance 2.0, 720p | Cards, room plate | 1 |
| 4 | Seedance 2.5 480p draft, upscaled to 2K | Last frame of Clip 3, cards, room plate | 3 (sparring, hiding, sketch version) |
| 5 | Seedance 2.5 480p draft, upscaled to 2K | Room and pit still, cards, lane plate, **exact final frame** | 1 |
| 6 | Kling 4.5, 45s | Opening still, cards, lane | None |
| 7 | Kling 4.5, 12s | One opening still | 1 (8s) |
| 8 | Kling 4.5, 18s | Opening still, exact final frame | None in the final round |
| 9 | Kling 4.5, 4s | First and last frame | None |
| 10 | Kling 4.5, 40s | **5 scene stills, 4 cards** | None as one clip. 8 earlier short drafts of the fight and ending were dropped |

Seedance also spent about 1,160 credits on scenes that never became a clip: a flashback, a soldiers scene, a 30s finale, a lane fight and the second sketch version. Kling had one 45s ending rejected (180 credits), where Omar liked only the killing blow.

## What was used and what wasn't

| Artifact | Folder | Verdict |
|---|---|---|
| Character and knife cards (12) | `Video Refs/` | **Essential.** 9 used. Militiaman, Recruit and Ablimit were not |
| Location plates (6) | `Setting References/` | **Essential.** 5 used, some almost unchanged on screen. The irrigation ditch was not |
| Model sheets (13) | `Model Sheets/` | **Useful.** They were the source for the cards |
| Late scene stills (S1 to S7 and clip openers) | `Scene Stills/` (rescued Dec 26, they were only in Dreamina and Claude's workspace) | **The most valuable images of the project** |
| Logo and title card | `Title Card/` | **Used** in the opening and the thumbnail |
| Keyframes (31) | `Keyframes (to review)/` | **Not used.** Some look like the film only because both came from the same plate |
| 3D previs line frames (16) | `Previs Line Frames/` | **Harmful.** The two clips made from them were rejected, about 650 credits |
| Rejected takes | `Animated Clips/Failed Clips/` | Not used. Same names as the good clips, which is risky |
| Music and sound | `Sound Tracks/` | **Used** |

## Checking the reflection against the evidence

| Omar's point | Verdict |
|---|---|
| Kling beat Seedance | **Agree, with a caveat.** Clips 1 to 3 were 720p and Clips 4 and 5 were 480p drafts upscaled, against native 1080p in Kling. Kling also came last, with better stills and prompts |
| Previs was useless | **Agree.** The model copied the mannequins. Claude recommended this route, and it was a bad call |
| Keyframes were wasted | **Agree.** The idea was right, the images were wrong: 31 separate moments from one-line prompts, many from the same camera angle, before the story was settled |
| Clips were cut too small | **Partly.** The 45s and 40s clips worked. But a 30s finale and a 45s ending both failed because they held too much story. The right unit is one scene, not the maximum length |
| Clips weren't planned around their start and end shots | **Agree, this is the main fix.** See below |
| Prompts should be less prescriptive | **Agree on where the detail goes.** Length wasn't the problem: approved prompts ran about 2,000 to 4,300 characters, much like the rejected ones. Details that must survive belong in the still. Zhao's cut went missing because the picture didn't show it |

## The joins

| Join | Planned? | Result |
|---|---|---|
| 1 to 2, 2 to 3 | No | The film jumps from the wall to the trees, then from dusk to night |
| 3 to 4 | Picture yes, sound no | Seamless picture, but a drone popped in at full volume |
| 4 to 5 | Partly | The hatch is opening, then the children are already being lowered in |
| 5 to 6 | **Yes, exact final frame** | Seamless |
| 6 to 7 | No | The first second was the soft source still. It was cut |
| 7 to 8 | Partly | Works as an action cut |
| 8 to 9 | **Yes, exact final frame** | Seamless |
| 9 to 10 | Partly | Same angle, slightly closer. Close to a jump cut |

The two joins with a planned final frame needed no repair.

## Mistakes that were Claude's

- Ran 31 keyframes from one-line prompts before there was a board.
- Recommended 3D previs, then wrote it into two 25s clips.
- Asked for an orbiting camera, which made the model invent new walls.
- Quoted 140 credits for three clips that cost 364.
- Tried to fit the rest of the story into one 30s clip.
- Kept fixing the hatch scene in the prompt instead of making a correct still first.
- Left the best stills outside the project folder until this review.

## The workflow to use next time

1. **Lock the script.** No images until the beats and dialogue are approved.
2. **Map the clips.** One clip is one scene or one unbroken stretch of story, 15 to 45s, with no more than 8 or 9 shots. Write each clip's opening and closing picture, and how it joins the next one, including sound.
3. **Make only what the board needs.** One card per character, one plate per place.
4. **Finish the storyboard stills.** One per change of place, pose or camera, about 5 for a 40s clip. Show every wound, prop, hand and piece of clothing that must stay.
5. **Watch the stills as a timed slideshow** and approve the pacing. This is free, and untested on this project.
6. **Draft in Kling at 480p** (4 credits a second) with the stills in story order plus the cards.
7. **Check the draft** for story, hands and props, joins, then sound (Omar listens).
8. **If a draft fails twice for the same reason, fix the still,** not the prompt.
9. **Render HD once** (15 credits a second).
10. **Assemble, level the sound, score and export.**

**Budget guide:** 3 minutes in Kling is about 720 credits of drafts plus 2,700 of HD. Allow 20% extra for retries: about 4,100. One 3,000-credit month covers a little over 2 minutes.

## Story history

Times are Eastern.

- **Dec 17:** knife and haircut photos collected.
- **Dec 22 to 24:** model sheets, plates and 31 keyframes.
- **Dec 25:** Clips 1 to 3, title card, several failed takes, the 30s finale, the previs attempt, then Clip 4 in the evening.
- **Dec 26, morning:** moved to Kling. Clips 5, 6 and 9.
- **Dec 26, afternoon:** Clips 7, 8 and 10.
- **Dec 26, evening:** music, three cuts, thumbnail, upload.

**Changes from the script:** the flashback, the ditch and recruit scene, the second rifleman and the militiaman were dropped. The fight grew longer, and Reyhan now closes Zhao's eyes.

**Sources:** Kling credit ledger, Dreamina credit totals and session list, production notes, and Omar's reflection.
