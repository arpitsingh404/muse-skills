---
name: threejs-3d
description: Browser me real-time 3D — scene code se, render farm bina.
---

# Three.js 3D

Browser me real-time 3D — scene code se, render farm bina.

Tool: [mrdoob/three.js](https://github.com/mrdoob/three.js) · License: MIT

## When to use
Interactive ya halka 3D scene chahiye jo browser me chale, ya video ke liye 3D background. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Scene = camera + light + mesh; geometry/material reuse karo, har object naya mat banao.
- Animation loop me sirf zaroori update; fps target fix rakho taaki recording smooth aaye.
- Video chahiye to canvas record karo ya frames capture karke ffmpeg se jodo; pehle chhota test clip.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Scene skeleton: camera, light, ek object
2. Objects + animation add karo
3. Browser me preview, fps check
4. Record/capture karke edit me jodo

## Anti-patterns
- Bina preview lamba capture; har frame me nayi geometry banana.
- Bina preview/test ke full-quality lamba render.

## Example
Ghoomta hua purana taala/chabi 3D me, title ke peeche background.
