# Before / After: token savings

## Reading a log
- Before: dump 4,000 lines (~40k tokens)
- After: `grep -i error | tail -20` (~400 tokens) — **99% saved**

## Codebase question
- Before: read 12 files fully (~30k tokens)
- After: `rg symbol` + 40-line slice (~600 tokens) — **98% saved**

## Research
- Before: 10 articles pasted (~25k tokens)
- After: 3 sources, claim+number+date table (~800 tokens) — **97% saved**

## History handoff
- Before: replay 200 messages (~60k tokens)
- After: state summary, IDs preserved (~1.5k tokens) — **97% saved**

## Reply
- Before: 3-paragraph status essay
- After: "Ho gaya — inbox 0 mail." — same information, **90% saved**
