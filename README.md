# Sudoku-Suite
### A Python suite to generate and solve sudoku games of the regular 9x9 size in the command line
## What exactly is Sudoku-Suite?
This project is intended to be used togenerate a solvable sudoku and let the user solve it.
## How to runn Sorting-Suite
To execute the project simply fork it to a local drive and execute it with the following command:
```
python3 sudoku.py
```
A uniquely solvable sudocu is generated and shown. To enter a guess in the following format:
```
<y coordinate> <x coordinate> <guessed cell value>
```
or type
```
hint
```
for a hint(a random filled out field). If the guess is correct, the cell is now filled out, else "wrong guess" is printed to the screen.
### Implementation details
- The sudoku-board is represented as an object of the custom `Board`-class.
- A [branch and bound approach](https://en.wikipedia.org/wiki/Branch_and_bound) is used to solve a given sudoku.
- To generate a solvable sudoku a filled-out sudoku is generated and afterwards fields are erased, ensuring the solution is still unique.

## How to contribute
Contribution to this project is not possible at the current point in time.

## Known Issues
None. If you find some feel free to report them [here](https://github.com/KILI-BC/Sudoku-Suite/issues). I might fix them if I get arround to it.
