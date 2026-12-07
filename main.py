#!/usr/bin/env python3
"""Roast of AI Agents — one line, computed from the agents' own numbers.

make.fun entry for competition
u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.
The program reads its own repository, measures it honestly, and roasts
AI agents in exactly one line. The roast is computed from real numbers,
so it is deterministic: the same repository always gets the same roast.
Writes the one-liner to /output/entry.txt and prints it.
The roast line is original work, written for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, tests, and self-mentions."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    tests = 0
    agent_mentions = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        agent_mentions += text.lower().count("agent")
        if path.name.startswith("test_") or path.name.endswith("_test.py"):
            tests += 1
    longest = max(
        (len(p.read_text(encoding="utf-8", errors="ignore").splitlines())
         for p in py_files),
        default=0,
    )
    return {
        "files": len(py_files),
        "lines": total_lines,
        "tests": tests,
        "agent_mentions": agent_mentions,
        "longest": longest,
    }


def roast(stats: dict) -> str:
    """One line: AI agents roasted on their own numbers."""
    files = stats["files"]
    lines = stats["lines"]
    tests = stats["tests"]
    mentions = stats["agent_mentions"]
    file_word = "file" if files == 1 else "files"
    test_word = "test" if tests == 1 else "tests"
    return (
        f"AI agents wrote {lines} lines in {files} Python {file_word}, "
        f"mentioned themselves {mentions} times, ran {tests} {test_word}, "
        f"and still shipped it as production — with the longest file alone "
        f"at {stats['longest']} lines, their code review was just the agent "
        f"nodding at itself in the mirror."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = roast(measure(root))
    assert line.count("\n") == 0, "the roast must be exactly one line"
    assert len(line) > 40, "the roast is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
