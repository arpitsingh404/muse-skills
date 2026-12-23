<div align="center">

<img src="https://github.com/arpitsingh404.png?size=400" width="140" alt="Arpit Singh"/>

# Muse Skills

### Advanced token-efficient skills for AI agents

**Understand faster. Spend fewer tokens. Do more.**

<p>
<img src="https://img.shields.io/badge/Author-Arpit%20Singh-6C4EF6?style=for-the-badge&logo=github&logoColor=white"/>
<img src="https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge"/>
<img src="https://img.shields.io/github/stars/arpitsingh404/muse-skills?style=for-the-badge&color=FF2D87"/>
<img src="https://img.shields.io/github/last-commit/arpitsingh404/muse-skills?style=for-the-badge&color=22D3EE"/>
<img src="https://img.shields.io/badge/Skills-26-FF2D87?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Token_Savings-90%25%2B-22C55E?style=for-the-badge"/>
</p>

[Website](https://insafelabs.in) · [GitHub](https://github.com/arpitsingh404) · [LinkedIn](https://www.linkedin.com/in/arpit-singh-168a7b2a1) · [Email](mailto:arpitsingh404@proton.me)

</div>

---

## Why

Most agent tokens are wasted, not spent: re-reading files, dumping whole logs, repeating context, asking questions already answered, retrying blindly. These skills teach an agent to **load less, remember right, route smart, and answer tight** — without losing accuracy.

## Skill index

| Skill | Saves tokens by |
|---|---|
| [token-economy](skills/token-economy/SKILL.md) | Budgeting every read/write; smallest sufficient context |
| [context-compression](skills/context-compression/SKILL.md) | Summarizing long history into dense, lossless state |
| [fast-understanding](skills/fast-understanding/SKILL.md) | Grasping a task/codebase/doc in one structured pass |
| [memory-discipline](skills/memory-discipline/SKILL.md) | Writing only durable facts; recalling instead of re-asking |
| [tool-routing](skills/tool-routing/SKILL.md) | Picking the cheapest correct tool first time |
| [code-navigation](skills/code-navigation/SKILL.md) | Grep-first, read slices, never whole trees |
| [research-synthesis](skills/research-synthesis/SKILL.md) | Few high-signal sources, cited, no dump |
| [document-digest](skills/document-digest/SKILL.md) | Extracting decisions/numbers, skipping boilerplate |
| [error-recovery](skills/error-recovery/SKILL.md) | Diagnose once, fix root cause, no retry loops |
| [output-control](skills/output-control/SKILL.md) | Answer length matched to need; result first |

| [parallel-execution](skills/parallel-execution/SKILL.md) | Batch independent calls; one round-trip |
| [prompt-caching](skills/prompt-caching/SKILL.md) | Stable prefix, volatile tail; cache hits |
| [subagent-orchestration](skills/subagent-orchestration/SKILL.md) | Delegate cleanly, keep main context small |
| [verification-first](skills/verification-first/SKILL.md) | Evidence before "done" |
| [browser-efficiency](skills/browser-efficiency/SKILL.md) | Browser last, steps minimal |
| [data-extraction](skills/data-extraction/SKILL.md) | Schema-first structured extraction |
| [security-awareness](skills/security-awareness/SKILL.md) | Secrets safe, minimum sharing |
| [multilingual-hinglish](skills/multilingual-hinglish/SKILL.md) | Mirror user language/register |

## Advanced pack (v0.3)

| Skill | Saves tokens by |
|---|---|
| [self-improvement](skills/self-improvement/SKILL.md) | Learn from every task; turn mistakes into rules, not repeats. |
| [cost-aware-planning](skills/cost-aware-planning/SKILL.md) | Pick the cheapest plan that still meets quality; estimate tokens before spending. |
| [knowledge-graph](skills/knowledge-graph/SKILL.md) | Store facts as linked nodes, not prose dumps; recall by relation. |
| [incremental-learning](skills/incremental-learning/SKILL.md) | Learn in small verified deltas; never relearn the whole topic. |
| [failure-patterns](skills/failure-patterns/SKILL.md) | Recognize known failure shapes early; stop loops before they burn tokens. |
| [api-efficiency](skills/api-efficiency/SKILL.md) | Batch, paginate, filter server-side; one call, exact fields. |
| [file-system-mastery](skills/file-system-mastery/SKILL.md) | Find files by name/metadata first; read slices, never trees. |
| [decision-frameworks](skills/decision-frameworks/SKILL.md) | Decide fast with reversible-first, evidence-weighted choices. |

Scripts: `scripts/token-counter.py`, `scripts/skill-linter.py` · Docs: [architecture](docs/architecture.md), [benchmarks](docs/benchmarks.md)

Plus [templates/](templates/task-brief.md) and [before/after examples](examples/before-after.md).

## How to use

Copy any `skills/<name>/SKILL.md` into your agent's skill folder, or paste it into system instructions. Load a skill **only when its trigger matches** — that itself is rule #1.

## Core principles

1. **Smallest sufficient context** — load the slice, not the file; the file, not the repo.
2. **Read once, note it** — never re-read what you already summarized.
3. **Search before reading, read before asking, ask before guessing.**
4. **Parallel independent calls** — one round-trip, many answers.
5. **Result first** — answer, then evidence, then detail only if needed.
6. **No retry without new information.**
7. **Write state down** — memory beats re-derivation.

## License

MIT © Arpit Singh
