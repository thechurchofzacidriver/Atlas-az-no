# 01 Library (500 prompts, 50 categories, 8 families)

Families: shape, emotion, body, type, trouble, material, collect, world (see `data/categories.json`, each category has Persian and English names, a fixed background color, a charter with engine/must/forbid, and a mode: gag or style).

How to use:
1. `python scripts/atlas.py cats` to list families and categories; `search "<words>" --fam <id>` to find prompts (matches id, titles, attitude, silhouette, gag, body text).
2. `get <id>` shows one prompt: `body` (the main text), `bgc` (background sentence), `scene` (set theme), `end` (end-frame edit), `motion`, `viral`, `risk`, `flags`, `needs`.
3. When the user is undecided, suggest 3 from `data/featured.json` (the app's 56 featured ids, one or two per category), not 20.
4. Respect each category's `charter`: do not mix two engines in one prompt, and never add the `forbid` items (for example object similes for head shapes in category 1).
5. 20 prompts are `fmt: scene`: they do not accept material, outfit or background swaps. Category 40 and 45 also refuse material changes.

Never paraphrase library bodies by hand; compose through the script so the structure the models respond to stays intact.
