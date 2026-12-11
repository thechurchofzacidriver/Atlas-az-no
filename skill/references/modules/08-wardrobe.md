# 08 Wardrobe and palette

Wardrobe modes: `reference` (keep the person's clothes), `fallback` (generic outfit, for face-only photos), `signature` (the brand tracksuit), and generated modes: knit, oversize, drape, tee, closet. Generated outfits are seeded so a locked design stays stable.

Details: knit patterns, oversize and drape pieces, tee prints and closet slots are in `references/source/wardrobe-knit-tee.js.txt` and `palettes-closet.js.txt`; signature outfit text in `signature-outfit.js.txt`.

Rules: scene prompts never change outfit; when a tee carries text, relax "no readable text" and drop "text" from the negatives; for face-only photos always choose fallback or signature.
