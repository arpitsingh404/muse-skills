---
name: ffmpeg-video
description: Video ka Swiss-army: cut, join, resize, caption burn, audio mix — ek command me.
---

# FFmpeg Video

Video ka Swiss-army: cut, join, resize, caption burn, audio mix — ek command me.

Tool: [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) · License: LGPL/GPL (build par depend)

## When to use
Koi bhi video operation: trim, merge, 9:16 crop, compress, subtitle burn, audio replace. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Pehle `ffprobe` se duration/resolution/codec dekho — andaze se command mat chalao.
- Cut bina re-encode: `ffmpeg -ss START -i in.mp4 -t DUR -c copy out.mp4` (fast, quality same). Frame-exact chahiye tabhi re-encode.
- Reels ke liye: scale/crop 1080x1920, loudnorm audio, caption burn ek hi pass me — baar-baar encode = quality loss.
- Command script/file me save karo; wahi kaam dobara ho to copy-paste, dobara sochna nahi.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. ffprobe se file check
2. Ek command me saare operations plan karo
3. Chhota sample par test
4. Full render, duration/size verify

## Anti-patterns
- Har chhote kaam ke liye re-encode; bina probe kiye galat crop.
- Bina preview/test ke full-quality lamba render.

## Example
116 sec episode ko 9:16, caption burn + voice loudnorm ek command me.
