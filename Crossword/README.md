Crossword
=========

This folder contains a CSP-based crossword generator and solver.

- `generate.py`: Implements a `CrosswordCreator` that sets up variables/domains, enforces node consistency and arc consistency (`ac3`), orders variables and values with heuristics, and uses backtracking search to produce completed crosswords; includes utilities to print or save the filled grid as an image.

How to run
- `python generate.py` (see file comments for options to print or save output).

Related coursework
- Solution and exploration for CS50-style constraint-satisfaction problems. See CS50 on YouTube for lectures and problem-set walkthroughs: https://www.youtube.com/@CS50
