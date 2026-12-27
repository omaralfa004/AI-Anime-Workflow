---
name: "kling-storyboard-clips"
description: "Use when writing Kling prompts or generating Kling video clips from finished storyboard stills, or when a Kling draft came out wrong and needs diagnosing."
---

# Kling clips from a storyboard

Needs finished stills and a clip map (see `anime-short-storyboard`). If they don't exist, make them first.

**The rule that matters most:** the picture carries what must stay the same, the prompt carries what changes. Anything the pictures don't show, Kling invents: a knife in the wrong hand, a missing wound, gloves, an extra child.

Tested on Kling 4.5 Preview, Dec 2026: up to 45s, 480p Draft then 1080p, up to 9 reference images. Check the live app, because previews change.

## Choose the mode

| Clip | Use |
|---|---|
| Several places or poses, 15 to 45s | First frame > Multi-Ref: scene stills in story order, then character cards. Up to 9 images |
| One place, one action | One opening still |
| Must land on an exact picture | First and last frame. Both must share the same camera and set, or people ghost and slide |

## Prompt template

Paste as one block. Give the attachments as a numbered list in the exact order.

```
The uploaded images are references only. Never show the reference sheet, a grid or a white background. Image1: [opening shot]. Image2: [next scene still]. ... Image6: [character name and what they always wear or carry]. ...

[Style in one line: 2D hand-drawn anime, ink weight, shading, light]. [Place, ground, weather]. [What must not appear]. [N] seconds.

Shot 1, 0-6s. Exactly Image1. [Who does what, in order, start to finish]. [What the camera does because of it].
Shot 2, 6-9s. Cut to [angle] of Image2. ...

Object rules: [one line per prop: how many, which hand, when it changes]. Exactly [n] people, each seen once.
Motion: real weight, every pose change fully animated, hands stay solid.
Sound: [effects tied to actions]. No music, no subtitles, no text.
```

## Writing the shots
- Shot times start at 0, touch end to end, and add up to the clip length. Show the sum.
- One main action per shot. 3s or more for a reaction, more for a kneel, a kill or a hug.
- Write actions as cause and effect in screen order. In fights, every strike has a wind-up, a hit and a reaction, and each move answers the last.
- Say when the camera is still. Never ask for an orbit around an interior: the model invents new walls.
- Place things by picture side ("on the right of the frame"). Avoid chains of left and right.
- Don't re-describe what the still already shows, except the few things that must survive.
- Don't write a detail as "don't forget". Put it in the still.
- Dialogue: name the speaker, quote the line, give it a shot of its own on the face, leave a pause before and after.
- Sound: name voices and effects you need (three children shouting a name together). Always ban music. A hidden drone in one clip will pop at the cut.
- Watch words with strong associations. "Mud brick" turned plaster into stone.

## Generate
1. Show the user: attachments in order, prompt, length, resolution, credits. Get a yes before spending.
2. Read the length and credits on the button right before submitting. The app changes the length by itself.
3. Draft at 480p.
4. Check the draft (below). Report what is wrong, including small things.
5. HD only after the user approves the draft. Once.
6. Save the prompt, stills and result together in the project folder.

If a Kling MCP connection is available and signed in, use it instead of clicking through the site. In a browser, never click unlabeled spots by script.

## Check a draft
Make a frame sheet with ffmpeg at 2 to 4 frames a second and look at it. Then look closer at every cut and every hand-off of an object.

- Story: does each beat read without the prompt?
- People: right number, right faces, no doubles
- Hands and props: right hand, right count, no shape changes, nothing teleports
- Wounds and clothes: present in every shot, same side
- Set: door, window and ground match the previous shot
- First second: is it a soft copy of the source still? Plan to trim it
- Joins: compare the last frame of the previous clip with the first frame of this one
- Sound: Claude can't hear it. The user listens to dialogue, voices and stray music before HD

## When it fails

| Problem | Fix |
|---|---|
| Detail missing or wrong (wound, prop, hand) | Correct the still, not the prompt |
| Room or lane changes between shots | Add a still of that angle, or drop the angle |
| Object changes state badly (hatch, coat) | One still per state, and cut between them |
| Rushed or confusing | Too much story. Split the clip or cut a beat |
| Stiff action | Add cause, contact and reaction. Give it more seconds |
| Figures fade or slide | First and last frame don't match. Use one opening still |
| Same fault twice | Stop retrying. Change the still or the plan |

Change one thing per retry. Two failed drafts of the same clip means going back to the board.