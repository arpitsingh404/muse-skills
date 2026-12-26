---
name: moviepy-editing
description: Python se video edit: clips, transitions, text, music — code me timeline.
---

# MoviePy Editing

Python se video edit: clips, transitions, text, music — code me timeline.

Tool: [Zulko/moviepy](https://github.com/Zulko/moviepy) · License: MIT

## When to use
Edit repeatable/scriptable chahiye — har episode same structure, sirf clips badle. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Timeline code me rakho: clips list, har clip ka start/duration; template ek baar, episode-wise sirf file naam badlo.
- TextClip/caption style ek jagah define karo; font/size har jagah dobara mat likho.
- Preview low-res/fps par, final render ek baar. Lambi timeline ho to pehle ffmpeg se clips taiyaar karo, MoviePy sirf jodne ke liye.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Clips + audio list banao
2. Template script me timeline set karo
3. Low-res preview dekho
4. Final export, verify

## Anti-patterns
- GUI editor wala kaam code me ghusana; bina preview full render.
- Bina preview/test ke full-quality lamba render.

## Example
Har episode: intro card + story clips + end card — ek script, naye clips dalo, video taiyaar.
