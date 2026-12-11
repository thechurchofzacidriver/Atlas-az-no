# 05 Scope engine: where does the prompt act?

Ask once: "On which part should it apply?" Options:
- **character** (default): only the reference person. The scene stays as the library defines it.
- **scene**: the person and the whole environment (`--scope scene`). For flat backgrounds the script builds a full-scale set around the library's scene theme using the same material; for scene prompts it adds an "applies to the whole environment" sentence.
- **objects** (`--scope objects --objects "the red car and the chairs"`): only the named objects change; people and the rest stay exactly as in the photo.
- **one of several people / one person only**: use module 07; the scope is a subject id, not the whole image.

Why this matters: image models spread any style across the frame unless told what to leave alone, so every non-target part gets an explicit "stays exactly as in the reference" sentence.

Combine with pose state (module 06). Example: real street photo to sugar pastille, whole scene, keep composition: `--scope scene --pose keep --material sugarpastille`. Only the parked car: `--scope objects --objects "the parked car" --pose edit`.

Note: objects scope and edit mode work on a user photo, not on a library character; they produce an edit instruction, so tell the user to attach the photo to the model.
