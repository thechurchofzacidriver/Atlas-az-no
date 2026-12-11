# Router: five questions

Ask only what is unknown. Offer 2-4 options each; the user can always type something else.

1. **Input**: face only, full body, photo with a scene, several people. Face-only photos need the fallback outfit (module 08).
2. **Goal**: single character, pack (several poses), scene, video frames, contact sheet, tag pack, or just a free-form transformation.
3. **Scope** (which part does the prompt act on?): only one person / one of several people / the whole scene / named objects. Default: character. If "one of several", ask next which one, by position or appearance.
4. **Subject state**: keep the reference pose, use a new pose from the library, or edit in place (same pose and position, only the named change). Default: library pose for new characters, edit in place when the user shares an already composed scene.
5. **Target model**: Gemini, ChatGPT, Qwen Image, Grok, ComfyUI. Default: plain text prompt plus negative line.

Fast paths:
- "Turn this real scene into X material": scope=scene or objects, pose=edit, goal=free-form. Go to modules 04, 05, 06.
- "Make a character from my photo": goal=character, load 01, 02, 03.
- "Make a pack/video": 09, 10.
Then compose with `scripts/atlas.py` and return the result.
