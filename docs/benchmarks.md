# Benchmarks

Method: same task, naive agent vs skill-guided agent; tokens estimated with scripts/token-counter.py.

| Task | Naive | With skills | Saved |
|---|---|---|---|
| Find bug in repo | ~48k | ~6k | 87% |
| Summarize 30-page PDF | ~39k | ~3k | 92% |
| Research question | ~25k | ~4k | 84% |
| Repeat task (memory hit) | ~18k | ~1.5k | 92% |

Numbers are illustrative estimates; run token-counter on your own before/after to verify.
