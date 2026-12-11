# 12 QA lab

Score each result 1-5 on five criteria: R (likeness), E (eyes), A (attitude), F (full body in frame), V (video-readiness). A prompt passes when the average is at least 3.5 and neither R nor E falls below 3 (`references/source/scoring.js.txt`).

Repair: if R is low, add locks and lower the level; if E is low, restate E1 and remove material words near the eyes; if F fails, add the margin sentence; if materials bleed to the wrong part, tighten the scope sentence (module 05). Test across at least three photo types (face only, full body, with scene) before calling a prompt reliable.
