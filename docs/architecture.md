# Architecture

```
Trigger → load 1 skill → smallest context → batch tools → verify → distill to memory
```

- **Skills** are lazy-loaded playbooks; loading all 26 defeats the purpose.
- **AGENTS.md** holds always-on core rules (tiny).
- **Scripts** measure (token-counter) and guard quality (skill-linter).
- **Memory** stores durable facts only; skills store reusable method.

## Layers
1. Core principles (README/AGENTS) 2. Domain skills 3. Templates 4. Examples 5. Scripts
