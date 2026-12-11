# 06 Subject state (pose handling)

`--pose` values:
- `keep`: prepend "keep the exact pose, position, camera angle, framing and expression of the reference". Use when the user wants a style transfer on their own photo.
- `library` (default, no flag): the library prompt's own pose and moment replace the reference pose.
- `edit`: output becomes an in-place edit instruction: same pose, position, camera, lighting and composition; change only the named target. Use for tweaks to an already generated or composed scene.

Choose by asking: "Should the person stay exactly as they stand in your image, or take the pose from the prompt?" If they say stay, use `keep` for full transformations and `edit` for partial ones.

For video frames the first frame uses `keep` or `library`; the end frame always uses edit wording (the library's `end` field).
