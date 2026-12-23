#!/usr/bin/env python3
"""Estimate tokens (~4 chars/token EN, ~2.5 for code/Hindi mix) and savings.
Usage: token-counter.py file... | --text "..." | --before a.txt --after b.txt"""
import argparse, pathlib, sys
def est(s): return max(1, round(len(s)/3.6)) if s else 0
def main():
    p=argparse.ArgumentParser(); p.add_argument("files",nargs="*"); p.add_argument("--text"); p.add_argument("--before"); p.add_argument("--after"); a=p.parse_args()
    if a.before and a.after:
        b=est(pathlib.Path(a.before).read_text(errors="ignore")); n=est(pathlib.Path(a.after).read_text(errors="ignore"))
        print(f"before ~{b} tokens\nafter  ~{n} tokens\nsaved  ~{b-n} ({(1-n/b)*100:.1f}%)" if b else "before empty"); return
    total=0
    if a.text: total+=est(a.text); print(f"text: ~{est(a.text)} tokens")
    for f in a.files:
        t=pathlib.Path(f).read_text(errors="ignore"); e=est(t); total+=e; print(f"{f}: {len(t)} chars ~{e} tokens")
    if a.files: print(f"TOTAL ~{total} tokens")
    if not a.files and not a.text: print(f"stdin ~{est(sys.stdin.read())} tokens")
if __name__=="__main__": main()
