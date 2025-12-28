# Overview
poemaQUADRADO builds constrained word-square puzzles from Brazilian names using integer programming. It searches for 6×6 grids where rows and columns form valid names, producing playful poetry-like squares.

# How It Works
`main.py` loads cleaned name lists from the repository, encodes letters to integers, and sets up a CP-SAT model with OR-Tools. Rows and columns are linked through element constraints to ensure every position matches, and the solver returns a feasible square within a time limit.

# Usage
Install `ortools` (see `requirements.txt`), add or adjust name lists under the project root, and run `python main.py`. The script prints the resulting square and the corresponding column words; rerunning with a new random seed generates different combinations.***
