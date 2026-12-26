---
name: comfyui-workflows
description: Node-graph se saare AI image/video workflows ek jagah control karo.
---

# ComfyUI Workflows

Node-graph se saare AI image/video workflows ek jagah control karo.

Tool: [comfyanonymous/ComfyUI](https://github.com/comfyanonymous/ComfyUI) · License: GPL-3.0

## When to use
Image/video generation ko repeatable pipeline banana hai — same style, same character, har baar. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Workflow ek baar banao, JSON save karo; agli baar sirf prompt/seed badlo, graph dobara mat banao.
- Model/LoRA naam + seed + prompt output ke saath note karo — result repeat karna ho to yahi kaam aayega.
- Batch chhota rakho, pehle 1 preview, phir batch. VRAM ke hisaab se model size chuno; OOM aaye to resolution ghatao, retry loop nahi.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Workflow load/banao, model fix karo
2. 1 preview generation
3. Seed/prompt tune, phir batch
4. Best output chuno, settings note karo

## Anti-patterns
- Har baar graph scratch se; bina seed note kiye 50 generations.
- Bina preview/test ke full-quality lamba render.

## Example
Har episode ke liye same style ke horror thumbnail/poster — ek workflow, sirf ghost badlo.
