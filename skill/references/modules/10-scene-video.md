# 10 Scene and video

Image to video flow: first frame (the composed prompt), end-frame edit (`end` field: same character, identity, materials, lighting), motion line (`motion` field, a few seconds of action), then the shared negative line (no cuts, no camera move, no new objects, no extra people).

Scene sets: handmade full-scale sets (clay, felt, foam, 3D, or any custom material via `--scope scene`) themed from the prompt's `scene` field; the character stands on the floor at true adult scale; no miniature props.

Rules: keep the camera fixed, never change the background between frames, keep the aspect ratio and lighting identical. Use `--format json` to get prompt, negative, end frame and motion in one object.
