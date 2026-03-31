Nim
===

This folder contains an implementation of the impartial combinatorial game Nim and a Q-learning AI.

- `nim.py`: Defines the `Nim` game structure (piles, moves), `NimAI` implementing Q-learning (`get_q_value`, `update_q_value`, `choose_action`), training via self-play, and utilities to run matches between AI and human.
- `play.py`: Trains the AI (e.g., `train(10000)`) and runs an interactive `play` loop.

How to run
- `python play.py` to train and then play against the trained AI.

Related coursework
- Reinforcement-learning style project similar to CS50 explorations. See CS50 on YouTube: https://www.youtube.com/@CS50
