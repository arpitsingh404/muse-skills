---
name: whisperx-subtitles
description: Word-level subtitle timing + speaker pehchan, auto captions ke liye.
---

# WhisperX Subtitles

Word-level subtitle timing + speaker pehchan, auto captions ke liye.

Tool: [m-bain/whisperX](https://github.com/m-bain/whisperX) · License: BSD-2-Clause (model alag)

## When to use
Video par sahi timing wale captions chahiye, khaaskar Hindi narration par. Load sirf tab jab ye tool kaam ka ho — smallest sufficient context.

## Rules
- Pehle audio saaf karo (noise kam, voice clear) — ganda audio = galat caption, model badalne se pehle audio fix karo.
- Language fix karke chalao (hi), word timestamps on rakho; output SRT/ASS lo.
- Caption line chhoti rakho (3-5 shabd) taaki reel par padha jaye; galtiyan sirf naam/number par manually check karo, poora dobara mat padho.
- ASS style ek template me rakho; ffmpeg se burn karo.
- Output verify kiye bina "ho gaya" mat bolo: file kholo/suno, duration/size check karo.
- Settings (seed, prompt, parameters) ek note me rakho — repeat kaam dobara sochna token waste hai.

## Workflow
1. Audio extract + saaf karo
2. WhisperX chalao, SRT/ASS lo
3. Naam/number spot-check
4. Style lagakar burn karo

## Anti-patterns
- Bina audio saaf kiye bada model; lambi caption lines.
- Bina preview/test ke full-quality lamba render.

## Example
Female narrator ki kahani par shabd-dar-shabd Hindi captions, reel-ready.
