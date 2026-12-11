# 09 Builder, pack, contact sheet, tag pack

- **Workshop (builder)**: assembles a prompt from eight sections: face, head, body, pose, wear, material, world, render. Options and compile logic: `references/source/builder-options.js.txt`, `builder-compile.js.txt` (includes the preset character packs such as wizard, dwarf, and the surprise-me roller).
- **Character pack**: several poses of one locked character; reuse the same seed, locks, outfit and material for every member and vary only pose/emotion.
- **Contact sheet**: a grid image of the character in many cells; grid wording and per-cell material in `references/source/contact-sheet-grid.js.txt`.
- **Tag pack**: slot-based character recipes (head, brow, eyes, nose ... prop, scene, style) with presets and duplicate checks: `references/source/tagpack.js.txt`.

When the user asks for a pack or sheet, first lock identity, outfit and material, then vary one slot at a time.
