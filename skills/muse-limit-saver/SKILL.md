---
name: muse-limit-saver
description: Reduce Muse usage limits and credits — plan before expensive calls, generate video/audio/images in one shot, reuse assets, avoid re-runs, and keep context small. Use when Muse limits run out fast, before video/image generation, or when the user asks to save credits/quota/tokens.
metadata:
  short-description: Save Muse limits/credits on video, image, and long tasks
argument-hint: "[task]"
---

# Muse Limit Saver

Cut Muse's credit/limit burn on expensive tasks — especially video, image,
audio, and long multi-step work — without lowering the final quality more
than needed.

## When to use
- User says limits/credits/quota ran out or finish too fast.
- Before any video, image, audio, or heavy multi-step generation.
- Before retrying a generation, changing output, or adding more clips.

## Rules
- **Plan first, generate once.** Write the full prompt, duration, aspect ratio,
  style, and shot list; get one explicit "go" before spending credits.
- **Smallest output that passes.** Shortest duration, lowest acceptable
  resolution/fps, single pass. Upscale/edit separately only if needed.
- **Never regenerate for a small fix.** Reuse the existing asset; trim, crop,
  re-time, or re-caption with local tools (FFmpeg etc.) instead of a new generation.
- **One video at a time.** No parallel or repeated generations; verify the
  first result before spending on the next clip.
- **Reuse assets.** Same character, voice, music, background, and templates
  across shots; cache prompts and settings in a short project note.
- **Cheap preview first.** Draft with text/storyboard/first-frame or a 1–2s
  sample; only generate the full clip after approval.
- **Keep context tiny.** Do not paste logs, long transcripts, or entire files;
  send only the exact prompt/slice needed. Summarize old results in 3–5 lines.
- **Check before heavy calls.** If the platform shows remaining credits/limits,
  read them first and say the likely cost/risk before proceeding.
- **Stop early.** If two attempts fail, diagnose the prompt/error; do not keep
  retrying blindly. Offer a cheaper local/manual path.
- **Batch related edits.** Make all prompt/script changes in one revision, then
  render once.

## Workflow
1. Clarify goal: duration, aspect ratio, quality bar, number of outputs.
2. Write a compact production plan (shots, assets, prompts) — no generation yet.
3. Ask for confirmation; estimate which steps are expensive.
4. Reuse existing assets; generate the minimum number of outputs.
5. Verify once; fix cheaply with local edits; only then consider one retry.
6. Save prompt/settings + final file path in 3 lines for future reuse.

## Anti-patterns
- Generating full video before storyboard/prompt approval
- Re-rendering the whole clip to change text, trim, or audio
- Regenerating the same asset because of a vague prompt
- Parallel heavy generations or repeated retries
- Pasting full logs/documents into chat instead of a summary

## Example
Bad: "make a video" → 5 full renders until it looks right.
Good: plan 4 shots → approve → 1 preview → 1 final render → local FFmpeg cut/caption.
