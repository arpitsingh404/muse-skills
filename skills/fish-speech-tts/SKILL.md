---
name: fish-speech-tts
description: Realistic AI voice, expression/pause control ke saath.
---

# Fish Speech TTS

Realistic AI voice, expression/pause control ke saath.

Tool: [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) · License: License model card par check karo (commercial terms alag ho sakte hain)

## When to use
Narration/character voice chahiye jo robotic na lage, emotion ke saath. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Script pehle chhote sentences me todo; ek generation = 1-2 line, lamba paragraph ek saath nahi.
- Pause/emotion marks script me hi rakho; speed/pitch ek baar set karke poori series me wahi rakho — voice consistency hi pehchan hai.
- Sirf apni ya permission wali voice clone karo; kisi aur ki voice bina ijazat nahi.
- Har line ki audio alag file (line01.wav) rakho; galat line sirf wahi dobara banao, poori narration nahi.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Script lines me todo
2. Voice/settings fix karo
3. Line-wise generate, sun ke check
4. ffmpeg/moviepy se timeline me lagao

## Anti-patterns
- Poora script ek generation me; har episode me alag voice settings.
- Bina preview/test ke full-quality lamba render.

## Example
Chudail ki dheemi, bhari awaaz wali lines — villain entry par.
