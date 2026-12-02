"""
Problem:     118. Graph Valid Tree
Difficulty:  Medium
Link:        https://neetcode.io/problems/valid-tree/question
Topic:       Graphs (10 / 13) | NeetCode 150 (#118 / 150)
Tags:        Depth-First Search, Breadth-First Search, Union Find, Graph

Problem Statement:
    Given `n` nodes labeled from `0` to `n - 1` and a list of undirected edges (each edge is a pair of nodes), write a function to check whether these edges make up a valid tree.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/cf8b3035-344d-455a-fcbe-cbe9d6121a00/public]

    Input: n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]

    Output: true

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/09155553-b851-4439-203e-8a8064ea9000/public]

    Input: n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]

    Output: false

    Note:
    * You can assume that no duplicate edges will appear in edges. Since all edges are `undirected`, `[0, 1]` is the same as `[1, 0]` and thus will not appear together in edges.

    Constraints:
    * `1 <= n <= 2000`
    * `0 <= edges.length <= 5000`
    * `edges[i].length == 2`
    * `0 <= a_i, b_i < n`
    * `a_i != b_i`
    * There are no self-loops or repeated edges.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.validTree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True, "Test 1 Failed"
    assert sol.validTree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False, "Test 2 Failed"
    print("✓ All test cases passed!")
