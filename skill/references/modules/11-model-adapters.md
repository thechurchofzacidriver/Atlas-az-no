# 11 Model adapters

Targets: Gemini, ChatGPT, Qwen Image, Grok, ComfyUI.
- Gemini / ChatGPT / Grok / Qwen: send the prompt text and attach the reference photo; put the NEGATIVE line as a final "Avoid:" sentence if the model has no negative field.
- ComfyUI: use compact text plus the separate NEGATIVE block (the app's "comfy" format collapses wording through the compaction table in `references/source/builder-compile.js.txt`).
- Export formats: plain text, JSON (`--format json`), CSV for batches (id, prompt, negative).

Ask for the model only if the user will paste the prompt directly; otherwise deliver plain text and negative.
