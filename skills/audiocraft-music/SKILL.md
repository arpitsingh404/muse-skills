---
name: audiocraft-music
description: Prompt se background music/sound — suspense BGM bina copyright tension.
---

# AudioCraft Music

Prompt se background music/sound — suspense BGM bina copyright tension.

Tool: [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) · License: MIT code, weights CC-BY-NC (commercial use check karo)

## When to use
Video ke liye background music ya sound effect chahiye jo copyright-free ho. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Prompt me mood + instrument + tempo likho: 'dark suspense, slow piano, low strings, no vocals'.
- Chhota clip (15-30 sec) banao, loop/edit ffmpeg se karo; poora 2-min ek generation me mat mango.
- Voice ke neeche BGM hamesha halka rakho (ducking); pehle voice lock, phir music level.
- Weights ka license commercial use se pehle check karo — code free hona matlab har use free nahi.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Mood prompt likho
2. Chhota clip generate, suno
3. Loop/trim ffmpeg se
4. Voice ke neeche mix, level check

## Anti-patterns
- BGM voice se tez; license check bina commercial video me use.
- Bina preview/test ke full-quality lamba render.

## Example
Raat 3 baje wala suspense piano loop horror episode ke peeche.
