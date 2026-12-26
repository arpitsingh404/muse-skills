---
name: hyperframes
description: HTML/CSS likho, deterministic MP4 render karo — motion graphics bina editor ke.
---

# HyperFrames

HTML/CSS likho, deterministic MP4 render karo — motion graphics bina editor ke.

Tool: [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) · License: Apache-2.0

## When to use
Title card, captions animation, lower-third, intro/outro ya poora explainer video code se banana hai. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Composition ek index.html hai: data-start/data-duration se timing, seekable (paused) animation use karo taaki har frame exact render ho.
- Node 22+ aur FFmpeg chahiye. `npx hyperframes init my-video`, preview browser me, `npx hyperframes render` se MP4.
- Text/number HTML me rakho — galti ho to ek line edit + re-render, poora video dobara shoot/generate nahi.
- Ek template bana ke reuse karo (title, caption, end-card); sirf text badlo, design dobara mat likho.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Template chuno/banao
2. HTML me text + timing dalo
3. Browser preview check
4. Render MP4, ffmpeg se main video me jodo

## Anti-patterns
- Har video ke liye naya design; non-seekable animation jo render me drift kare.
- Bina preview/test ke full-quality lamba render.

## Example
Episode title card: 'EPISODE 2 — ...' fade-in + khoon-jaisa drip text, har episode me sirf naam badlo.
