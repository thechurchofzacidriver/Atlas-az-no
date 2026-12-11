---
name: atlas-az-no
description: Modular prompt engine for turning a real person's photo into a collectible 3D caricature character (felt, clay, foam, 3D, sugar-pastille or any custom material), with a 500-prompt library, identity locks, wardrobe, scene sets, character packs, contact sheets, video first/last frames and per-model exports. Use this whenever the user mentions اطلس از نو, atlas az no, character from a photo, caricature prompt, تبدیل عکس به کاراکتر, پرامپت کاراکتر, خمیری/نمدی/فومی, پاستیل شکری, applying a material or style to only one person or only the scene, keeping or changing a subject's pose, character pack, contact sheet, or Gemini/ChatGPT/Qwen/Grok/ComfyUI image prompts, even if they never name the skill.
---

# Atlas az-no: modular character prompt engine

This skill is the full, modular version of the "اطلس از نو" app. Nothing from the app is dropped; each capability lives in its own module and you load only what the request needs. Reply in the user's language (default Persian).

## Step 1: frame the job with the router (max 5 questions)

Read `references/modules/00-router.md`, then ask only the questions whose answers are still unknown, using tappable options when the tool exists. The five axes are: input, goal, **scope** (which part the prompt acts on), **subject state** (pose handling), target model. Skip any axis the user already answered.

## Step 2: load the modules the framing points to

| Need | Module |
|---|---|
| Pick or search a library prompt | `modules/01-library.md` |
| Level, eyes, background, scene set, colors | `modules/02-tuner.md` |
| Hijab, glasses, beard, child, marks | `modules/03-identity-locks.md` |
| Any material, open catalog incl. custom | `modules/04-materials.md` |
| Which part is affected (one person, one of several, whole scene, named objects) | `modules/05-scope-engine.md` |
| Keep, change or edit the subject's pose | `modules/06-pose-state.md` |
| Several people in one image | `modules/07-multi-subject.md` |
| Outfits, palette, knit, tee | `modules/08-wardrobe.md` |
| Build from parts, character pack, contact sheet, tag pack | `modules/09-builder-pack-sheet.md` |
| First/last frame, motion, scene sets | `modules/10-scene-video.md` |
| Export for a specific model | `modules/11-model-adapters.md` |
| Score results, repair weak output | `modules/12-qa-lab.md` |

Load several when the request spans them (for example material + scope + pose).

## Step 3: compose deterministically with the script

`scripts/atlas.py` holds the exact composition logic ported from the app (level and eye swaps, material injection, scene sets, locks, negatives) and extends it with scope and pose state.

```
python scripts/atlas.py search "sleepy" --fam emotion
python scripts/atlas.py get 26.01
python scripts/atlas.py compose 26.01 --level L2 --locks glasses \
   --material sugarpastille --scope scene --pose keep
python scripts/atlas.py compose 26.01 --pose edit --material-text "<custom>" --scope objects --objects "the red car"
```

Always give the user the final prompt plus its NEGATIVE line, and say in one sentence which scope and pose handling you applied, so a wrong guess is easy to correct.

## Data and sources

- `data/prompts/<family>.json` holds the 500 prompts (8 families); `data/categories.json` the 50 categories and families.
- `data/materials.json`, `locks.json`, `E1/E2.txt`, `negative.txt` feed the script.
- `references/source/*.js.txt` are the app's original logic blocks (builder options, tag pack, contact-sheet grid, palettes, level-3 repair). Read them when a module says to; they are the ground truth for details not repeated in the modules.
- `references/original-app-guide.md` is the app's own user guide.

## Principles

- Eyes always stay photoreal and alive in every material; never override E1/E2 sentences.
- Identity first: locks and the "preserve exact identity" sentence survive any edit.
- A material goes only where the scope says; say so explicitly in the prompt text, because image models spread styles everywhere unless told otherwise.
- If the user's goal is outside the library, extend (module 04 and 05 show how) instead of forcing a library prompt.
