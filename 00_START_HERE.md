# AI anime workflow: start here

A kit for making AI-generated anime shorts and weekly episodes, built from what worked and failed on **Pichaq** (Dec 2026, 3:12 short by Omar Alfageeh).

## If you are an AI model
1. Read this page, then `01_WORKFLOW.md`.
2. Load the skill for the stage you are in, from `skills/`.
3. Before writing a prompt or a still, open the matching example in `examples/`. **Look at the images, not just the text.** Start with `examples/approved/clip_10_ending/`.
4. The examples show method, not content. Do not reuse Pichaq's characters, lines or plot in another project.
5. If the skill, the workflow and the user disagree, the user wins.

## Rules that matter most
1. **No video until the storyboard is approved.**
2. **The picture carries what must stay the same. The prompt carries what changes.**
3. **One clip is one scene,** 15 to 45 seconds. Not shorter by habit, not longer because the model allows it.
4. **Every clip has a planned first picture, last picture and join,** including the sound.
5. **Only attach images that look like the finished film.** Models copy sketches and mannequins.
6. **Draft at 480p. Render HD once,** after the user approves.
7. **The same fault twice means fix the still,** not the prompt.
8. **Ask before spending credits.** Read the price on the button first.
9. **Say plainly what is wrong.** Claude can't hear audio, so the user checks all sound.

## What's inside

| Path | What it is |
|---|---|
| `01_WORKFLOW.md` | The full process, stage by stage, with templates |
| `02_RETROSPECTIVE.md` | What happened on Pichaq and what it cost |
| `skills/anime-short-storyboard/` | Stages 1 to 5: script to approved board |
| `skills/kling-storyboard-clips/` | Stages 6 and 7: prompts, drafts, checks, HD |
| `skills/ai-short-final-cut/` | Stages 8 to 10: edit, score, export, thumbnail |
| `examples/README.md` | Index of every example and what it teaches |

## Using the skills
- **Claude app:** add each `SKILL.md` as a skill in your account.
- **Claude Code:** copy the three folders inside `skills/` into `~/.claude/skills/`, or into `.claude/skills/` in one project.
