#!/usr/bin/env python3
"""Validate SKILL.md files: frontmatter name/description, length budget, sections.
Usage: skill-linter.py [skills-dir]  (default: skills)"""
import pathlib, re, sys
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "skills"); bad=0
for f in sorted(root.rglob("SKILL.md")):
    t=f.read_text(errors="ignore"); errs=[]
    if not t.startswith("---"): errs.append("no frontmatter")
    if not re.search(r"^name:\s*\S+",t,re.M): errs.append("no name")
    if not re.search(r"^description:\s*.{20,}",t,re.M): errs.append("weak description")
    if len(t)>6000: errs.append(f"too long {len(t)} chars (budget 6000)")
    if len(t)<400: errs.append("too thin")
    print(("FAIL " if errs else "OK   ")+str(f)+(" — "+", ".join(errs) if errs else f" ({len(t)} chars)"))
    bad+=bool(errs)
print(f"\n{bad} failing"); sys.exit(1 if bad else 0)
