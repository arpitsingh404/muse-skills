---
name: manim-animation
description: Concept/math/diagram animation Python code se, frame-perfect.
---

# Manim Animation

Concept/math/diagram animation Python code se, frame-perfect.

Tool: [3b1b/manim](https://github.com/3b1b/manim) · License: MIT

## When to use
Koi concept, map, timeline, graph ya diagram samjhana hai jo bolne se clear nahi hota. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Scene ko chhote steps me todo: ek Scene = ek idea. `manim -pql scene.py SceneName` low quality preview pehle.
- Text kam rakho, shape/movement zyada; voiceover ke hisaab se wait() timing rakho.
- Final sirf `-qh` high quality; preview renders delete karte raho, disk/token dono bachega.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Concept ko 3-5 visual steps me todo
2. Scene code likho, low-quality preview
3. Timing voiceover se match karo
4. High-quality render, edit me jodo

## Anti-patterns
- Poora paragraph screen par; bina preview seedha high-quality render.
- Bina preview/test ke full-quality lamba render.

## Example
Horror lore timeline: gaon ka naksha, 100 saal purani haveli tak raasta line draw hota hua.
