# Data structures and algorithms practice

Practice problems by language. Each language folder has its own run setup.

| Folder | What's there | Run |
| --- | --- | --- |
| `python/` | Interview practice, one folder per pattern; each problem is a stub plus tests | `cd python && python3 -m pytest problems/00_warm_up/test_two_sum.py` |
| `javascript/` | Earlier pattern notes, sorting and searching, Codewars solutions | `cd javascript && node "Searching Algorithms/binary search.js"`; tests with `npm test` |

## Python setup (once)

```sh
cd python
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## How a problem works

1. Open the stub, for example `python/problems/00_warm_up/two_sum.py`. Write the approach, time and space in its docstring before coding.
2. Fill in the function until its tests pass: `python3 -m pytest problems/00_warm_up/test_two_sum.py`.
3. Commit the solution.

The tests are written for this repo; each stub links to the original problem. Which problem to do each day, and when to redo one from memory, comes from the learning loop's `practice` command, which schedules redos with the same spaced repetition (FSRS) as the rest of the loop.
