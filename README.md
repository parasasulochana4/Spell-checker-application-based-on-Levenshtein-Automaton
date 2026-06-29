# Spell Checker Application Based on Levenshtein Algorithms

A Python implementation of a spell checker that uses four different Levenshtein distance algorithms to find and suggest corrections for misspelled words.

## Project Structure

```
spell_checker_project/
├── main.py              # Main entry point of the application
├── algorithms.py        # Implementation of all four Levenshtein algorithms
├── dataset.txt          # Dictionary of English words for spell checking
├── requirements.txt     # Project dependencies (none, uses standard library)
└── README.md            # This file
```

## Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

## Installation

1. **Install Python** (if not already installed):
   - Windows: Download and install from [Python's official website](https://www.python.org/downloads/)
   - macOS: `brew install python` (using Homebrew) or download from the website
   - Linux (Ubuntu/Debian): `sudo apt update && sudo apt install python3`
   - Linux (Fedora): `sudo dnf install python3`

2. **Verify Python Installation**:
   ```bash
   python --version
   # or
   python3 --version
   ```

3. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd spell_checker_project
   ```
   
   Or simply download the files and extract them to a folder.

## How to Run

1. **Navigate to the project directory**
   ```bash
   cd path/to/spell_checker_project
   ```

2. **Run the spell checker**
   ```bash
   python main.py
   ```
   or
   ```bash
   python3 main.py
   ```

3. **Follow the on-screen instructions**
   - Enter a word to check
   - Enter the maximum edit distance (1-3)

## Dataset Format

The `dataset.txt` file contains a list of English words, one per line. The words include:
- Common English words
- Plurals and possessives
- Proper nouns
- Words of varying lengths

Example:
```
about
above
absent
abuse
...
```

## Example Usage

### Example 1: Simple word with edit distance 1

```
==================================================
Spell Checker Application Based on Levenshtein Algorithms
==================================================

Enter a word to check: helo
Enter maximum edit distance (1-3): 1

==================================================
Input Word: helo
Max Edit Distance: 1
==================================================

--- Levenshtein Matrix ---
Time Taken: 0.000997 seconds
Suggestions:
- hello
- help
- hero
- hell
- held
- helm
- helot
- halo
- helve
- hello's

--- Levenshtein Vector ---
Time Taken: 0.000997 seconds
Suggestions:
- hello
- help
- hero
- hell
- held
- helm
- helot
- halo
- helve
- hello's

--- Levenshtein Automaton ---
Time Taken: 0.002991 seconds
Suggestions:
- hello
- help
- hero
- hell
- held
- helm
- helot
- halo
- helve
- hello's

--- Levenshtein Trie ---
Time Taken: 0.000997 seconds
Suggestions:
- hello
- help
- hero
- hell
- held
- helm
- helot
- halo
- helve
- hello's

==============================
Final Accuracy & Speed Report
==============================
Fastest Algorithm: Levenshtein Vector (0.000000 seconds)
All algorithms returned the same results.
```

### Example 2: Word with edit distance 2

```
==================================================
Spell Checker Application Based on Levenshtein Algorithms
==================================================

Enter a word to check: computr
Enter maximum edit distance (1-3): 2

==================================================
Input Word: computr
Max Edit Distance: 2
==================================================

--- Levenshtein Matrix ---
Time Taken: 0.001994 seconds
Suggestions:
- computer
- compute
- computer's
- computes
- computed
- computing
- computerize
- computer's
- computer's
- computer's

[More suggestions...]

--- Levenshtein Vector ---
Time Taken: 0.001994 seconds
Suggestions:
- computer
- compute
- computer's
- computes
- computed
- computing
- computerize
- computer's
- computer's
- computer's

[More suggestions...]

--- Levenshtein Automaton ---
Time Taken: 0.003988 seconds
Suggestions:
- computer
- compute
- computer's
- computes
- computed
- computing
- computerize
- computer's
- computer's
- computer's

[More suggestions...]

--- Levenshtein Trie ---
Time Taken: 0.000997 seconds
Suggestions:
- computer
- compute
- computer's
- computes
- computed
- computing
- computerize
- computer's
- computer's
- computer's

[More suggestions...]

==============================
Final Accuracy & Speed Report
==============================
Fastest Algorithm: Levenshtein Trie (0.000000 seconds)
All algorithms returned the same results.
```

## Algorithms Implemented

1. **Levenshtein Matrix**
   - Uses a full 2D dynamic programming matrix
   - Time complexity: O(m*n)
   - Space complexity: O(m*n)

2. **Levenshtein Vector (Optimized)**
   - Uses two rows for space optimization
   - Time complexity: O(m*n)
   - Space complexity: O(min(m, n))

3. **Levenshtein Automaton**
   - Uses a state-based approach to find words within a given edit distance
   - More efficient for larger dictionaries
   - Time complexity: O(k*n) where k is the number of states

4. **Levenshtein Trie**
   - Uses a trie data structure for efficient prefix-based searching
   - Time complexity: O(m*L) where L is the average word length
   - Space complexity: O(N*L) where N is the number of words

## Performance Notes

- The performance of each algorithm may vary based on:
  - Length of the input word
  - Maximum edit distance
  - Size of the dictionary
  - System resources

- In general, the Trie-based implementation tends to be the fastest for larger dictionaries, while the Matrix and Vector implementations are simpler but may be slower for large inputs.

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

[Your Name]

## Acknowledgments

- The Levenshtein distance algorithm by Vladimir Levenshtein
- Various online resources and research papers on efficient string matching
