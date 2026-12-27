# AI Anime Workflow

A storyboard-first workflow for making AI-generated anime shorts, with three Claude skills and worked examples from a finished film.

![Clip 10 of Pichaq, start to finish](examples/approved/clip_10_ending/frames.jpg)

I built this from **Pichaq**, my first AI-animated short (3:12, December 2026). Some of it worked and a lot of it wasted credits. This repo keeps both, so the next film, mine or yours, starts from what worked.

**The main lesson:** finish the storyboard before you generate any video. Pichaq's best clip was a 40-second ending made from five finished stills and four character cards. It came out right on the first draft. Meanwhile, 31 keyframes made before the story was settled never reached the film.

## What's inside

| Path | What it is |
|---|---|
| [`00_START_HERE.md`](00_START_HERE.md) | Short brief for an AI model using this kit |
| [`01_WORKFLOW.md`](01_WORKFLOW.md) | The full process in ten stages, with templates and a credit budget |
| [`02_RETROSPECTIVE.md`](02_RETROSPECTIVE.md) | What happened on Pichaq: what got used, what got wasted and why |
| [`skills/`](skills) | Three Claude skills, one for each phase |
| [`examples/`](examples/README.md) | Real prompts, input images and results, both approved and rejected |

## The process

1. **Story:** lock the script, then map it into clips. One clip is one scene.
2. **Storyboard:** make finished stills in story order. Approve the pacing before any video.
3. **Generate:** draft at 480p, fix the still when a draft fails twice, render HD once.
4. **Finish:** edit, level the sound, score and export.

You approve the work at four points along the way.

## Use the skills

| Skill | Use it for |
|---|---|
| [`anime-short-storyboard`](skills/anime-short-storyboard/SKILL.md) | Script to approved storyboard, before any video |
| [`kling-storyboard-clips`](skills/kling-storyboard-clips/SKILL.md) | Kling prompts, drafts, checks and HD |
| [`ai-short-final-cut`](skills/ai-short-final-cut/SKILL.md) | Edit, sound, score, export and thumbnail |

**Claude Code:**

```bash
git clone https://github.com/omaralfa004/AI-Anime-Workflow.git
mkdir -p ~/.claude/skills
cp -R AI-Anime-Workflow/skills/* ~/.claude/skills/
```

**Another AI tool:** give it this folder and ask it to read `00_START_HERE.md` first.

## Start with these examples

- [**The ending**](examples/approved/clip_10_ending/PROMPT.md): the one to copy. Exact prompt, all nine inputs and the result.
- [**The same ending without a storyboard**](examples/rejected/loose_45s_ending/PROMPT.md): why it failed.
- [**3D sketches**](examples/rejected/previs_sketches/NOTES.md): why you shouldn't attach mannequins as references.
- [**The film**](examples/pichaq_film_small.mp4): a small copy, with sound. It contains violence and some blood.

## Good to know

- Tested on one film. The timed slideshow in stage 5 is a recommendation I haven't tried yet.
- Prices and limits are for Kling 4.5 Preview in December 2026. Check them before you budget.
- Kling numbers come from its credit ledger. Dreamina numbers are estimates.
- The scripts in `examples/edit/scripts/` are working files. Change the paths before you run them.

## Credits

**Direction:** Omar Alfageeh ([portfolio](https://omaralfageeh.com)). **Images and video:** Seedream and Seedance (Dreamina), Kling. **Prompts, edit, sound mix and documentation:** Claude, under my direction.

**Music and sound effects in the film,** via Freesound and Pixabay: ETHNICsoundscapes, ajneye, cabled_mess, neilsher, Samuel F. Johanns. Those belong to their creators.

## License

- **The workflow is free to use** under the [MIT License](LICENSE): the skills, guides, prompts, notes and scripts.
- **Pichaq is not.** The film, script, images, story, characters and logo are all rights reserved. See [`LICENSE-PICHAQ.md`](LICENSE-PICHAQ.md) for the full list.
