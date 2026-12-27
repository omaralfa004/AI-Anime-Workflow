---
name: "ai-short-final-cut"
description: "Use when assembling finished AI video clips into a short film: trims, joins, sound levels, royalty-free score, export and YouTube thumbnail."
---

# Final cut for an AI short

Work on copies. Never change the original clips. Number every version and keep the earlier ones.

Claude can measure sound but can't hear it. Say so, and tell the user exactly which seconds to listen to.

## 1. Inspect every clip
- Size, frame rate, length, whether it has sound, average loudness.
- Exact cut points: `select='gt(scene,0.18)',showinfo`
- Dialogue times: transcribe with faster-whisper (`small.en`). Check that each line is the scripted one.
- Hidden music: AI clips often contain a faint drone. Tag 5 second windows with an AudioSet model (`MIT/ast-finetuned-audioset-10-10-0.4593`) and list any window where Music scores above about 0.2.
- First second of each clip: look for a soft copy of the source still, and trim it.

## 2. Trims and joins
Propose trims as a table (clip, from, to, why) and get a yes.

For each join, view the last frame and the first frame side by side. Look for repeats, jump cuts, missing time, and a freeze where two clips share a frame. Cut on exact frame numbers, and check a word isn't clipped.

**Sound across the join.** If one clip opens on a drone the other doesn't have, lead into it: build a tone from that clip's own steady sound, fade it in over about 4 seconds under the end of the previous clip, reach the same level at the cut, and fade it out over the next second.

## 3. Assemble
- 1920x1080, 24 fps, H.264, AAC. One file per segment with the same settings, then join with the concat demuxer.
- Count the frames actually written for each segment and build the sound timeline from those counts, or the sound drifts.
- Bring quiet clips up and loud ones down so dialogue sits at a similar level. Short fades at every edit to avoid clicks. Finish near -16 LUFS with a limiter at about -1 dB.

## 4. Score
- Plan by story, not by clip. List where the music starts, what it says, and where it stops. Silence is a choice: use it before a threat, on a killing blow, and before a line that must land.
- Pick music that fits the place and culture, and say honestly when it's only close.
- Check each track's page for the license, an AI-generated label and Content ID. Avoid the last two. Record the title, author, link and any credit owed.
- Ask before downloading. If a site asks someone to confirm they are human, the user does that step.
- End drums on an actual hit in the picture. Start a track on one of its own note onsets.
- Keep music under the dialogue and at or below the clip's own effects in a fight.

## 5. Export
- `Title_Full_Cut_vN.mp4`
- Separate music, clip sound and silent picture files, all matching that version, for CapCut
- Check: it decodes to the end, picture and sound lengths match, frames at every edit look right, loudness and peak are in range

Tell the user what changed, what to listen to and at what times.

## 6. Thumbnail
- One subject, one light source, one short title. If two things are the same size, shrink one.
- 1920x1080, under 2 MB. Always look at it at 168 pixels wide before showing it.
- Use the project's vector logo if there is one. Put it over the background and clear of the subject.
- Bright letters, a slightly darkened background behind them, and a thin soft dark edge. No heavy outline or glow.
- Keep the bottom right corner empty for the video length.
- Check that a hand is the correct hand before generating around it.

## 7. Close the project
Save the stills, prompts and final files in the project folder, and note what each generation cost. The next project's budget comes from these numbers.