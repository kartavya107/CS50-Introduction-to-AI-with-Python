Parser
======

Small parser that uses a context-free grammar to produce parse trees and extract noun-phrase chunks.

- `parser.py`: Defines a CFG, uses NLTK's `ChartParser` to parse sentences, `preprocess` to tokenize and filter tokens, and `np_chunk` to extract noun-phrase chunks from parse trees.

How to run
- `python parser.py "A sentence to parse"` (requires `nltk` and downloaded corpora).

Related coursework
- Natural language parsing exercises commonly covered in CS50's AI modules; see CS50 on YouTube: https://www.youtube.com/@CS50
