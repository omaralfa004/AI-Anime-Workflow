# The workflow

Ten stages. Four of them end with the user's approval (**GATE**). Stages 1 to 5 cost little or nothing, so that is where changes should happen.

| Stage | Output | Skill | Cost |
|---|---|---|---|
| 1. Script lock | Beat sheet | `anime-short-storyboard` | Free |
| 2. Clip map | Clips, joins, budget | `anime-short-storyboard` | Free |
| 3. Cards and plates | One card per character, one plate per place | `anime-short-storyboard` | Image credits |
| 4. Storyboard stills | Finished stills in story order | `anime-short-storyboard` | Image credits |
| 5. Timed slideshow | Approved pacing | `anime-short-storyboard` | Free |
| 6. Drafts | 480p clips | `kling-storyboard-clips` | 4 credits a second |
| 7. HD | 1080p clips | `kling-storyboard-clips` | 15 credits a second |
| 8. Edit | Picture lock | `ai-short-final-cut` | Free |
| 9. Sound and score | Final mix | `ai-short-final-cut` | Free |
| 10. Export and close | Film, thumbnail, notes | `ai-short-final-cut` | Up to one or two images |

Prices are for Kling 4.5 Preview on Dec 26, 2026. Check them again every project.

**Not proven yet:** stage 5 was never run on Pichaq, and the full process has not been tested from start to finish on a second project. Update this file after the next one.

## Set up the project folder

```
Project Name/
  01 Script/
  02 Cards/
  03 Plates/
  04 Storyboard/      Clip_03_still_2_kneeling.jpg
  05 Drafts/          Clip_03_draft_1.mp4, Clip_03_draft_1_rejected.mp4
  06 Approved/        Clip_03.mp4
  07 Final/           Title_Full_Cut_v1.mp4
  Clip_Map.md
  Prompts.md          every prompt sent, with its attachments
  Credits.csv         time, credits, type, clip, outcome
```

Save stills and prompts here the moment they are made. On Pichaq the best stills nearly got lost, because they only existed in the image app and a chat workspace.

---

## Stage 1. Lock the script

1. List every beat in one line, with what the viewer should feel.
2. Read each line of dialogue against what the character is doing at that second.
3. Mark setups and payoffs. A setup has to be readable on screen.
4. Cut beats that do nothing for the story.

```
| # | Beat | Viewer feels | Sets up / pays off | Dialogue |
```

**Pichaq lessons:** a flashback and a soldiers scene were generated, then cut as non-sequiturs. "Closer to your body. The blade is part of your arm" was rewritten because Memet was only playing. The grain trail drives the plot but is easy to miss in Clip 2.

**GATE 1:** the user approves the beats and dialogue.

## Stage 2. Map the clips

Group beats into clips. One clip is one scene, or one unbroken stretch of story.

- 15 to 45 seconds, no more than 8 or 9 shots.
- 3 seconds or more for a reaction, 6 to 8 for a kneel, a hug or a death.
- A single decisive action can be a short clip of its own (Clip 9, 4 seconds).

```
| Clip | Sec | Beats | Opens on | Ends on | Join | Sound across the join |
```

A filled example, with what went right and wrong at each join, is in `examples/clip_map.md`.

**Budget:** `seconds x (draft price + HD price) x 1.2`

| Length | Drafts at 4/s | HD at 15/s | With 20% for retries |
|---|---|---|---|
| 1:00 | 240 | 900 | about 1,370 |
| 1:30 | 360 | 1,350 | about 2,050 |
| 3:00 | 720 | 2,700 | about 4,100 |

Compare the total with the balance on the account. Don't buy a plan or credits before this number exists.

**GATE 2:** the user approves the clip map and the budget.

## Stage 3. Cards and plates

- **Character card:** full body and face on plain white. See `examples/cards/`.
- **Prop card:** only for props that matter to the story, showing every state (in the sheath, out of it).
- **Plate:** one clean picture of each place. See `examples/plates/`.
- Write one layout sentence for each place and reuse it word for word.
- Skip anyone who isn't in the clip map. Three of Pichaq's 12 cards were never used in the film.

## Stage 4. Storyboard stills

This stage decides the quality of the film. Give it the most care.

1. For each clip, write a card for every still:

```
Clip 10, still 3 of 5
Shows: Reyhan kneels and closes the sergeant's eyes
Camera: knee height, looking straight across the lane, same as still 2
Left / right / foreground / background: ...
Hands: right holds the knife, tip on the dirt. Left is empty
Must be visible: torn uniform, cut strap, broken dagger by the hand
Must not appear: snow, coat, second knife
Made by: editing still 2
```

2. Test rough composition on a free or unlimited image model if the plan has one. Make the final version on the best model.
3. Build each still by editing an approved one. Prompts that worked are in `examples/still_prompts.md`.
4. Look at every still at full size. Check hands, count of people, wounds and their side, clothes, props, ground and weather.
5. Lay all the stills side by side in order. Fix any two that share a framing without a reason.

**How many:** one per change of place, pose or camera. Five for a 40 second clip was enough.

## Stage 5. Timed slideshow

Hold each still for its planned length and add dialogue as text or a temporary voice.

```
# slides.txt: one "file" line and one "duration" line per still. Repeat the last file line at the end.
ffmpeg -f concat -safe 0 -i slides.txt -vf "scale=1920:1080,fps=24,format=yuv420p" board_v1.mp4
```

Watch it once without stopping. Is it clear with no explanation? Does any part drag or rush? Does each join make sense?

**GATE 3:** the user approves the board. After this, story changes get expensive.

## Stage 6. Draft in Kling

For each clip:

1. Pick the mode:
   - **Several scenes:** Multi-Ref, stills in story order, then cards. Up to 9 images. Example: Clip 10.
   - **One place, long action:** opening still plus cards. Example: Clip 6.
   - **Must land on an exact picture:** first and last frame with the same camera. Examples: Clips 8 and 9.
2. Write the prompt from the template in `kling-storyboard-clips`.
3. Show the user the attachments in order, the prompt, the length and the price. Wait for a yes.
4. Generate at 480p, and log the credits.
5. Review it:

```
Clip __ draft __            Verdict: approve / fix / back to the board
Story reads without the prompt:
People, faces, count:
Hands and props:
Wounds and clothes in every shot:
Room and light:
Join with previous clip:    Join with next clip:
Soft first second to trim:
Sound (user listens):  dialogue / voices / stray music
What is wrong, most important first:
```

6. If it needs a retry, change one thing. If the same fault comes back, fix the still.

**Order:** draft every clip before rendering any in HD, so a story problem shows up while it is still cheap.

**GATE 4:** the user approves each draft, including its sound.

## Stage 7. HD

- Render each approved draft once.
- Look at the HD version again. Check the first second, the hands and the joins.
- Drafts can expire. Don't leave approved ones waiting for days.

## Stage 8. Edit

1. Inspect every clip: size, frame rate, sound, cut points, dialogue times.
2. Propose trims in a table with reasons. The Pichaq list is in `examples/edit/edit_list.md`.
3. Join at 1920x1080, 24 fps. Count the frames really written.
4. View the last and first frame of every join side by side.

## Stage 9. Sound and score

1. Look for hidden music in the clips.
2. Level the dialogue between clips.
3. Plan the score by story, silence included. See `examples/edit/score_cues.md`.
4. Lead into any clip that opens on a drone.
5. Give the user exact times to listen to.

## Stage 10. Export and close

1. Export the film, a silent picture file, the music and the clip audio, all with the same version number.
2. Make the thumbnail. A before and after is in `examples/thumbnail/`.
3. Save the final prompts, stills and credits.
4. Write down what was rejected and why, then update this workflow and the skills.

---

## Who does what

| Omar | Claude |
|---|---|
| Story, taste and final say | Beats, clip map, prompts, review sheets |
| Approves at each gate | Says what is wrong before being asked |
| Listens to all sound | Measures loudness, finds cut points and hidden music |
| Approves spending, buys credits | Quotes prices from the button, logs them |
| Ticks human checks and signs in | Stops at them and says so |

## When things go wrong

| Sign | Likely cause | Go back to |
|---|---|---|
| Missing wound, wrong hand, extra prop | It isn't in the still | Stage 4 |
| Room changes between shots | No still for that angle, or an orbiting camera | Stage 4 |
| Rushed, confusing | Too much story in one clip | Stage 2 |
| Dull, flat | Same camera again, no reactions | Stage 4 |
| Blocky, stiff people | Sketches or mannequins were attached | Stage 6 |
| Jarring join | First and last pictures weren't planned | Stage 2 |
| Sound pops at a cut | One clip opens on a drone | Stage 9 |
| Credits running out | HD before approval, or no budget | Stage 2 |
