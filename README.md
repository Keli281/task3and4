# AI Foundations — Tasks 3 & 4

Brief collection of Prolog and Python exercises for Foundations of AI.

## Contents
- [familytree.pl](familytree.pl) — Prolog family tree program with facts and relationship rules (grandparent, sibling, aunt/uncle, cousin). Includes a `run/0` predicate to display queries.
- [search_algorithms.py](search_algorithms.py) — Python implementation of Breadth-First Search (BFS) and Depth-First Search (DFS) with sample graphs and example runs.
- [media/](media/) — Supporting media (images, diagrams) used for the assignment (if any).

## Prerequisites
- SWI-Prolog (for `familytree.pl`). Install from https://www.swi-prolog.org/
- Python 3.8+ (for `search_algorithms.py`).

## How to run
Open a terminal in the project folder (`d:\pc\Documents\AI_foundations\task3and4`) and run:

Bash / macOS / Linux (if `swipl` is on PATH):
```bash
swipl -s familytree.pl -g run -t halt
python search_algorithms.py
```

Windows (full path to SWI-Prolog if not on PATH):
```powershell
"C:\Program Files\swipl\bin\swipl.exe" -s familytree.pl -g run -t halt
python search_algorithms.py
```

## What to expect
- `familytree.pl` prints grandchildren of `john`, aunts/uncles of `alice`, and lists siblings via the `run.` query.
- `search_algorithms.py` prints the graph, then runs BFS and DFS for sample start/goal pairs and shows the found paths.

## Notes
- The Prolog file defines simple family relations and sample queries — feel free to extend the facts and rules.
- The Python script is intended for educational demonstration; graphs are defined inline and printed to console.

## Author
- Natalie Awinja

## License
- Feel free to reuse for educational purposes. No formal license specified.
