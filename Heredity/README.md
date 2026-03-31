Heredity
========

This folder computes exact gene/trait inheritance probabilities for a family pedigree.

- `heredity.py`: Loads a CSV pedigree, enumerates all possible gene/trait assignments, computes joint probabilities using unconditional gene probabilities and inheritance/mutation rules, and accumulates/normalizes marginal distributions for each person.

How to run
- `python heredity.py family.csv`

Related coursework
- Probabilistic reasoning and enumeration exercise similar to CS50 problem sets. See CS50 on YouTube: https://www.youtube.com/@CS50
