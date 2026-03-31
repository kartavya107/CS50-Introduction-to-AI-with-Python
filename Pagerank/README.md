Pagerank
========

Implements PageRank algorithms over a corpus of HTML files.

- `pagerank.py`: `crawl` parses HTML files to build a link graph; `transition_model` builds probability distributions for random surfers; `sample_pagerank` computes PageRank by sampling; `iterate_pagerank` computes PageRank iteratively until convergence.

How to run
- `python pagerank.py corpus` where `corpus` is a folder of HTML files.

Related coursework
- Web algorithms and PageRank are covered in CS50/CS50W materials; see CS50 on YouTube: https://www.youtube.com/@CS50
