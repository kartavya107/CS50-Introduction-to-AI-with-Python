Attention
=========

This folder contains utilities for inspecting a masked-language BERT model and notes on attention analysis.

- `mask.py`: Loads a pre-trained BERT model and tokenizer, finds the mask token in input text, prints top-K predicted tokens for the mask, and visualizes self-attention per layer/head. Useful for exploring attention patterns and generating attention diagrams.
- `analysis.md`: Human-readable observations about attention heads and example sentences.

How to run
- `python mask.py "Your sentence with [MASK] token"`

Related coursework
- These files are associated with CS50 coursework and exploration. See CS50 on YouTube for lecture videos and problem-set walkthroughs: https://www.youtube.com/@CS50
