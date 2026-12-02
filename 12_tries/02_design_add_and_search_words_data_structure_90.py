"""
Problem:     090. Design Add and Search Word Data Structure
Difficulty:  Medium
Link:        https://neetcode.io/problems/design-word-search-data-structure/question
Topic:       Tries (2 / 3) | NeetCode 150 (#90 / 150)
Tags:        String, Depth-First Search, Design, Trie

Problem Statement:
    Design a data structure that supports adding new words and searching for existing words.

    Implement the `WordDictionary` class:

    * `void addWord(word)` Adds `word` to the data structure.
    * `bool search(word)` Returns `true` if there is any string in the data structure that matches `word` or `false` otherwise. `word` may contain dots `'.'` where dots can be matched with any letter.

    Example 1:

    Input:
    ["WordDictionary","addWord","addWord","addWord","search","search","search","search"]
    [[],["day"],["bay"],["may"],["say"],["day"],[".ay"],["b.."]]

    Output:
    [null, null, null, null, false, true, true, true]

    Explanation:
    WordDictionary wordDictionary = new WordDictionary();
    wordDictionary.addWord("day");
    wordDictionary.addWord("bay");
    wordDictionary.addWord("may");
    wordDictionary.search("say"); // return false
    wordDictionary.search("day"); // return true
    wordDictionary.search(".ay"); // return true
    wordDictionary.search("b.."); // return true

    Constraints:
    * `1 <= word.length <= 25`
    * `word` in `addWord` consists of lowercase English letters.
    * `word` in `search` consist of `'.'` or lowercase English letters.
    * There will be at most `2` dots in `word` for `search` queries.
    * At most `10,000` calls will be made to `addWord` and `search`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class WordDictionary:

    def __init__(self):
        pass
        

    def addWord(self, word: str) -> None:
        pass
        

    def search(self, word: str) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    wd = WordDictionary()
    wd.addWord("day")
    wd.addWord("bay")
    wd.addWord("may")
    assert wd.search("say") is False, "Test 1 Failed"
    assert wd.search("day") is True, "Test 2 Failed"
    assert wd.search(".ay") is True, "Test 3 Failed"
    assert wd.search("b..") is True, "Test 4 Failed"
    print("✓ All test cases passed!")
