Degrees
=======

This folder finds degrees of separation between actors using BFS over a movie–actor graph.

- `degrees.py`: Loads CSV datasets (people, movies, credits), builds a graph mapping people to movies and co-stars, and uses BFS (`shortest_path`) to find the shortest connection (sequence of (movie, person) pairs) between two actors.
- `util.py`: Implements small search utilities (`Node`, `StackFrontier`, `QueueFrontier`) used by `degrees.py`.

How to run
- `python degrees.py "Person Name A" "Person Name B"`

Related coursework
- Typical CS50 graph-search exercise (BFS). See CS50 on YouTube: https://www.youtube.com/@CS50
