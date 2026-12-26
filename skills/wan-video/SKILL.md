---
name: wan-video
description: Photo/text se AI video clips: shot-by-shot generate, phir edit me jodo.
---

# Wan 2.2 Video

Photo/text se AI video clips: shot-by-shot generate, phir edit me jodo.

Tool: [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) · License: Apache-2.0 (weights/model card dobara check karo)

## When to use
Horror/AI film ke liye character, scene ya acting shot chahiye jo camera se shoot nahi ho sakta. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Pehle shot list banao: har clip 3-6 sec, ek action, ek camera move. Lamba clip = zyada fail + zyada GPU time.
- Reference photo saaf, front-facing, achhi light wali rakho; prompt me sirf action + camera + mood likho, poori kahani nahi.
- Seed fix karke 2-3 variants banao, best chuno; seed + prompt file me note karo taaki re-render repeat na ho.
- Chhota resolution/fps par preview, final sirf selected shot ka. Har generation ka output naam shot-number se rakho (s01_take2.mp4).
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Shot list + reference photo fix karo
2. Prompt: subject, action, camera, light, mood — 2 line max
3. Preview render, best take chuno
4. Final render karke ffmpeg/moviepy skill ko handoff

## Anti-patterns
- Ek hi prompt me poora scene badalna; bina seed note kiye baar-baar render.
- Bina preview/test ke full-quality lamba render.

## Example
Chudail entry shot: purani haveli darwaza, slow push-in, diya flicker — 5 sec clip, phir voiceover.
