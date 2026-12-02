"""
Problem:     119. Number of Connected Components in an Undirected Graph
Difficulty:  Medium
Link:        https://neetcode.io/problems/count-connected-components/question
Topic:       Graphs (11 / 13) | NeetCode 150 (#119 / 150)
Tags:        Depth-First Search, Breadth-First Search, Union Find, Graph Theory

Problem Statement:
    You have an undirected graph of `n` nodes labeled from `0` to `n - 1`. You are given an integer `n` and an array `edges` where `edges[i] = [aᵢ, bᵢ]` indicates that there is an edge between `aᵢ` and `bᵢ` in the graph.

    Return the number of connected components in the graph.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/d99cd414-340e-4c6f-083b-1f00fdf9eb00/public]

    Input:
    n = 5, edges = [[0,1],[1,2],[3,4]]

    Output: 2

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/3f57f075-5114-473a-b198-b6da0da1cd00/public]

    Input:
    n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]

    Output: 1

    Constraints:
    * `1 <= n <= 2000`
    * `1 <= edges.length <= 5000`
    * `edges[i].length == 2`
    * `0 <= aᵢ < n`
    * `0 <= bᵢ < n`
    * `aᵢ != bᵢ`
    * There are no repeated edges.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.countComponents(5, [[0, 1], [1, 2], [3, 4]]) == 2, "Test 1 Failed"
    assert sol.countComponents(5, [[0, 1], [1, 2], [2, 3], [3, 4]]) == 1, "Test 2 Failed"
    print("✓ All test cases passed!")
