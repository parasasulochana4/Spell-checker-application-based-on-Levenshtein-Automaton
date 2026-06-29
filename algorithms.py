import time
from typing import List, Tuple, Dict, Set

# Levenshtein Matrix Implementation
def levenshtein_matrix(word1: str, word2: str) -> int:
    """
    Calculate Levenshtein distance using a full matrix.
    Returns the minimum number of single-character edits (insertions, deletions, substitutions)
    required to change word1 into word2.
    """
    m, n = len(word1), len(word2)
    # Create a matrix of size (m+1) x (n+1)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Initialize first row and column
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    # Fill the matrix
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j],    # deletion
                    dp[i][j-1],    # insertion
                    dp[i-1][j-1]   # substitution
                )
    
    return dp[m][n]

# Levenshtein Vector Implementation (Optimized Space)
def levenshtein_vector(word1: str, word2: str) -> int:
    """
    Calculate Levenshtein distance using two rows for space optimization.
    This reduces space complexity from O(m*n) to O(min(m, n)).
    """
    if len(word1) < len(word2):
        return levenshtein_vector(word2, word1)
    
    m, n = len(word1), len(word2)
    prev_row = list(range(n + 1))
    
    for i in range(1, m + 1):
        curr_row = [i] * (n + 1)
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                curr_row[j] = prev_row[j-1]
            else:
                curr_row[j] = 1 + min(
                    prev_row[j],    # deletion
                    curr_row[j-1],  # insertion
                    prev_row[j-1]   # substitution
                )
        prev_row = curr_row
    
    return prev_row[n]

# Levenshtein Automaton Implementation
class State:
    """State class for Levenshtein Automaton"""
    def __init__(self, positions: List[Tuple[int, int]]):
        self.positions = positions
    
    def is_final(self, max_dist: int, word_len: int) -> bool:
        """Check if any position is at the end of the word within max distance"""
        return any(i >= word_len and d <= max_dist for i, d in self.positions)
    
    def step(self, c: str, word: str, max_dist: int) -> 'State':
        """Transition to next state based on character c"""
        new_positions = []
        
        for i, d in self.positions:
            # If we're past the end of the word, we can only delete
            if i >= len(word):
                if d + 1 <= max_dist:
                    new_positions.append((i, d + 1))
                continue
                
            # If the characters match, we can move forward with the same distance
            if word[i] == c:
                new_positions.append((i + 1, d))
            
            # Try all possible operations (insert, delete, substitute)
            if d < max_dist:
                # Insertion
                new_positions.append((i, d + 1))
                # Deletion
                new_positions.append((i + 1, d + 1))
                # Substitution
                new_positions.append((i + 1, d + 1))
        
        # Remove duplicates and sort by position then distance
        unique_positions = {}
        for i, d in new_positions:
            if i in unique_positions:
                if d < unique_positions[i]:
                    unique_positions[i] = d
            else:
                unique_positions[i] = d
        
        # Keep only the minimum distance for each position
        new_positions = sorted(unique_positions.items())
        new_positions = [(i, d) for i, d in new_positions if d <= max_dist]
        
        return State(new_positions) if new_positions else None

def levenshtein_automaton(word: str, max_dist: int) -> List[str]:
    """
    Find all words in the dataset within max_dist of the input word
    using a Levenshtein automaton approach.
    """
    # This is a simplified implementation that uses the State class
    # In a full implementation, you would preprocess the dictionary into a trie
    # and traverse it with the automaton states
    
    # For this implementation, we'll use a simple linear scan through the words
    # and check each one with the automaton
    
    # Load the dataset
    with open('dataset.txt', 'r') as f:
        dictionary = [line.strip() for line in f if line.strip()]
    
    results = []
    
    for dict_word in dictionary:
        # Initialize the automaton state
        state = State([(0, 0)])
        
        # Process each character in the dictionary word
        for c in dict_word:
            if not state:
                break
            state = state.step(c, word, max_dist)
        
        # Check if we have a match
        if state and state.is_final(max_dist, len(word)):
            # Calculate the actual distance to be sure
            dist = min(d for i, d in state.positions if i >= len(word))
            results.append((dict_word, dist))
    
    # Sort by distance, then alphabetically
    results.sort(key=lambda x: (x[1], x[0]))
    return [word for word, dist in results]

# Trie-based Implementation
class TrieNode:
    """Node for the Trie data structure"""
    def __init__(self):
        self.children = {}
        self.is_end = False

class LevenshteinTrie:
    """Trie with Levenshtein distance search"""
    def __init__(self):
        self.root = TrieNode()
        self.words = set()
    
    def insert(self, word: str) -> None:
        """Insert a word into the trie"""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        self.words.add(word)
    
    def search_within_distance(self, word: str, max_dist: int) -> List[Tuple[str, int]]:
        """
        Find all words in the trie within max_dist Levenshtein distance from word.
        Returns a list of (word, distance) tuples.
        """
        results = []
        n = len(word)
        
        # Initialize the first row of the dynamic programming table
        current_row = list(range(n + 1))
        
        # Recursive search through the trie
        for char in self.root.children:
            self._search_recursive(
                self.root.children[char], 
                char, 
                word, 
                current_row, 
                "", 
                results, 
                max_dist
            )
        
        # Sort by distance, then alphabetically
        results.sort(key=lambda x: (x[1], x[0]))
        return results
    
    def _search_recursive(self, node: TrieNode, char: str, word: str, 
                         prev_row: List[int], 
                         current_word: str,
                         results: List[Tuple[str, int]], 
                         max_dist: int) -> None:
        """Recursive helper function for trie search"""
        columns = len(word) + 1
        current_row = [prev_row[0] + 1]  # First element is always insertion cost
        
        # Build one row for the current character
        for col in range(1, columns):
            insert_cost = current_row[col - 1] + 1
            delete_cost = prev_row[col] + 1
            
            if word[col - 1] != char:
                replace_cost = prev_row[col - 1] + 1
            else:
                replace_cost = prev_row[col - 1]
            
            current_row.append(min(insert_cost, delete_cost, replace_cost))
        
        # If this node is an end node and the last element in the row is within max_dist, add to results
        if node.is_end and current_row[-1] <= max_dist:
            results.append((current_word + char, current_row[-1]))
        
        # If any value in the current row is <= max_dist, continue searching
        if min(current_row) <= max_dist:
            for char, child in node.children.items():
                self._search_recursive(
                    child, 
                    char, 
                    word, 
                    current_row, 
                    current_word + char,
                    results, 
                    max_dist
                )

def levenshtein_trie(word: str, max_dist: int) -> List[str]:
    """
    Find all words in the dataset within max_dist of the input word
    using a trie-based approach.
    """
    # Build the trie if it doesn't exist
    if not hasattr(levenshtein_trie, 'trie'):
        trie = LevenshteinTrie()
        with open('dataset.txt', 'r') as f:
            for line in f:
                word = line.strip()
                if word:
                    trie.insert(word)
        levenshtein_trie.trie = trie
    
    # Get results from the trie
    results = levenshtein_trie.trie.search_within_distance(word, max_dist)
    return [word for word, dist in results]
