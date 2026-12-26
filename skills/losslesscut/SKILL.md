---
name: losslesscut
description: Bina quality loss trim/cut — re-encode hi nahi hota.
---

# LosslessCut

Bina quality loss trim/cut — re-encode hi nahi hota.

Tool: [mifi/lossless-cut](https://github.com/mifi/lossless-cut) · License: GPL-2.0

## When to use
Lambi recording se hissa kaatna hai, quality bilkul same rakhni hai, jaldi hai. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Cut points keyframe par rakho — lossless cut wahi saaf hota hai; frame-exact chahiye to ffmpeg re-encode use karo.
- Pehle segments mark karo, phir ek saath export; baar-baar file mat kholo.
- Export ke baad duration check karo; naam segment-number se rakho.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. File kholo, cut points mark karo
2. Segments export karo
3. Duration/quality verify
4. Edit pipeline me bhejo

## Anti-patterns
- Frame-exact cut ki umeed lossless se; chhote trim ke liye poora re-encode.
- Bina preview/test ke full-quality lamba render.

## Example
1 ghante ki recording se sirf kahani wala 90 sec hissa, quality same.
