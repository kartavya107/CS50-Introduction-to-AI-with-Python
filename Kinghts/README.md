Kinghts
========

This folder encodes Knights-and-Knaves logic puzzles using propositional logic and performs model checking.

- `logic.py`: Defines logical sentence structures (`Symbol`, `Not`, `And`, `Or`, `Implication`, `Biconditional`) and a `model_check` function to test entailment over truth assignments.
- `puzzle.py`: Builds logical formulas representing specific puzzles and uses `model_check` to determine which claims are entailed (e.g., who is a knight).

How to run
- `python puzzle.py` to evaluate the included puzzles.

Related coursework
- Logic and propositional reasoning examples in CS50. See CS50 on YouTube: https://www.youtube.com/@CS50
