---
name: "anime-short-storyboard"
description: "Use when turning a script into an AI-generated anime short or episode, before any video is generated: beats, clip map, joins, storyboard stills, assets and credit budget."
---

# Anime short: storyboard first

The output is an approved board: finished stills in story order, plus a clip map that says how every clip starts, ends and joins the next. Nothing goes to a video model until that exists. Generation is handled by `kling-storyboard-clips`, editing by `ai-short-final-cut`.

Why: on Pichaq, the best clip (40s, right on the first draft) was made from 5 finished scene stills plus 4 character cards. 31 loose keyframes made before the story was settled never reached the film.

## Order of work

Stop for the user's approval after steps 1, 2 and 5. Those are the cheap places to change your mind.

### 1. Lock the script
- List the beats, one line each, with the feeling the viewer should have.
- Fix dialogue now. Read each line against what the character is actually doing on screen.
- Mark every setup and its payoff (a trail of grain, a father's knife). A setup must be readable on screen, not just mentioned.
- Cut beats before cutting time per beat. Leave room for reactions and silence.

### 2. Clip map
One clip is one scene or one unbroken stretch of story: 15 to 45s, at most 8 or 9 shots. Not the shortest unit, and not the longest the model allows. A 30s clip holding five scenes failed; so did a 45s one with too much story.

| Clip | Length | Beats | Opens on (exact picture) | Ends on (exact picture) | Join to next | Sound across the join |
|---|---|---|---|---|---|---|

Pick a join type on purpose:
- **Continue:** the last picture of clip N is the first picture of clip N+1. Safest. Generate N with that picture as its final frame.
- **Cut on action:** a movement starts in N and lands in N+1, from a clearly different angle.
- **Change of place or time:** end on something that leaves (a door closing, a look off screen) and open on a wide shot of the new place.

Check every join for:
- Same angle, slightly closer. This reads as a jump cut. Change the angle or the size clearly.
- The same framing opening two clips in a row. This reads as a repeat.
- Missing time: if the hatch is opening in N, the children can't already be halfway down in N+1.
- Sound that starts or stops dead on the cut.

### 3. Assets, only what the board needs
- One two-view card per character (full body and face) and one per key prop. Multi-view sheets are for design, not for attaching.
- One plate per place. Write its layout in one sentence and never change it: which wall has the door, window, post.
- If something changes state (a hatch, a rug, a coat), make a still of each state. Do not leave it to the prompt.
- No card for a character who isn't on the board.

### 4. Storyboard stills
- One still per change of place, pose or camera. About 5 for a 40s clip, not one per shot.
- Rough composition tests go on whatever image model the user has free or unlimited. Check the plan's included models first. Pay for the final version only.
- Vary the camera on purpose: height, distance, over the shoulder, high, low. If two stills share a plate's camera, redo one.
- Build new stills by editing an approved one ("Edit Image 1. Keep the same camera, lane, light and faces. Change only the following"). This keeps the set and faces steady.
- Never use 3D mannequins or rough sketches as references for a video model. It copies them.

**Every still must already show what has to survive the clip.** Go through this list for each one:
- Which hand holds which object, and what the other hand does
- Wounds and blood, on the correct side (say "on the right side of the picture", not only "his left")
- Clothes on or off, torn or whole; sheath empty or full
- Every object on the ground
- Exact number of people
- Weather and ground (snow and frost creep in unless ruled out)
- Five fingers, correct hand, one of each prop

Look at each still at full size before showing it. Say plainly what is wrong.

### 5. Timed slideshow
Put the stills on a timeline at their planned lengths with the dialogue as text or temporary voice, using ffmpeg. The user watches it once for pacing. It costs nothing. Anything dull or confusing here will be dull or confusing in the clip.

### 6. Budget
Read current prices off the generate button; they change. As of Dec 2026 on Kling 4.5: 4 credits a second for a 480p draft, 15 for HD.

`total = seconds x (draft + HD) x 1.2`

Show the user the total against their balance before starting. Never recommend a second plan or a credit pack until the board is approved and the total is known.

## Files
Save as you go, in the project folder, not only in the chat or the image app:
`01 Script/`, `02 Cards/`, `03 Plates/`, `04 Storyboard/Clip_03_still_2_kneeling.jpg`, `05 Drafts/`, `06 Approved/`, `07 Final/`.
Rejected takes get `_rejected` in the file name, never the same name as a good one.

## Hand off
Write `Clip_Map.md` with the table, the still for each shot, the cards to attach in order, and the must-keep list for each clip.