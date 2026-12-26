---
name: blender-mcp
description: Prompt se 3D scene: modelling, light, camera — Blender ko agent chalata hai.
---

# Blender MCP

Prompt se 3D scene: modelling, light, camera — Blender ko agent chalata hai.

Tool: [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) · License: MIT (Blender GPL)

## When to use
3D object/scene chahiye — haveli, kamra, prop — jo 2D image/video se nahi ban raha. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Blender + MCP addon chalao, agent ko ek-ek kaam do: pehle blockout (basic shapes), phir material, phir light, phir camera.
- Har step ka screenshot/render preview lo; galat ho to wahi step fix karo, poora scene dobara nahi.
- Low-poly + simple material rakho — render time aur fail dono kam. Final frame/clip hi bahar nikalo, .blend file sambhal ke rakho reuse ke liye.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Scene brief: objects, camera angle, mood light
2. Blockout banao, preview dekho
3. Material + light + camera set karo
4. Still/clip render karke edit me use karo

## Anti-patterns
- Ek prompt me poora detailed scene; bina preview final render.
- Bina preview/test ke full-quality lamba render.

## Example
Andheri haveli ka 3D corridor, ek jalta diya, camera dheere aage — opening shot.
