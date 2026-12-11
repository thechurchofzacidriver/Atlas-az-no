# 04 Materials: an open catalog

Built-in (`data/materials.json`): felt, clay, 3d, foam, clayfelt, foamfelt, 3dfoam, feltclay, sugarpastille. Use `--material <key>`.

Any other material is allowed: pass `--material-text "<description>"`. Write the description by this recipe so it behaves like the built-ins:
1. Start with the target: "Skin, hair, body and clothing in/as ..." (the script strips this prefix when the scope is not the character).
2. Surface and structure (what it is made of, grain, translucency).
3. Light behavior (matte, sugar sparkle, soft glow, never plastic-shiny).
4. Edges and construction (seams, mold lines, stitching, thumbprints).
5. Honest imperfections.
6. Close with "never ..." for the two most likely failure looks.
The eyes are protected by the E1/E2 sentence; never let a material description mention eyes.

Example already built in: sugar-coated fruit pastille candy (chewy gelatin body, crystalline sugar crust, translucent edges).

Check for mixed materials: when a library prompt names several materials in its body (clay, felt, plush), `apply_mat` replaces them; state "overrides any other material" if needed.
