Minesweeper
===========

An implementation of the Minesweeper game and an AI that uses logical inference to play.

- `minesweeper.py`: Implements the `Minesweeper` game model, `Sentence` KB entries, and `MinesweeperAI` (KB updates, inference of safe cells and mines, `make_safe_move`, `make_random_move`).
- `runner.py`: A Pygame-based GUI that runs the game loop, renders the board, accepts player input, and can run the AI.

How to run
- `python runner.py` (requires `pygame` to run the GUI).

Related coursework
- Classic CS50 project exploring logical inference and agent design. See CS50 on YouTube: https://www.youtube.com/@CS50
