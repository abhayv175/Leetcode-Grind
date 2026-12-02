"""
Problem:     120. Redundant Connection
Difficulty:  Medium
Link:        https://neetcode.io/problems/redundant-connection/question
Topic:       Graphs (12 / 13) | NeetCode 150 (#120 / 150)
Tags:        Depth-First Search, Breadth-First Search, Union Find, Graph Theory

Problem Statement:
    You are given a connected undirected graph with `n` nodes labeled from `1` to `n`. Initially, it contained no cycles and consisted of `n-1` edges.

    We have now added one additional edge to the graph. The edge has two different vertices chosen from `1` to `n`, and was not an edge that previously existed in the graph.

    The graph is represented as an array `edges` of length `n` where `edges[i] = [ai, bi]` represents an edge between nodes `ai` and `bi` in the graph.

    Return an edge that can be removed so that the graph is still a connected non-cyclical graph. If there are multiple answers, return the edge that appears last in the input `edges`.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/1a966522-e4d9-4215-18a1-4df7d26c3700/public]

    Input: edges = [[1,2],[1,3],[3,4],[2,4]]

    Output: [2,4]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/5cf17b17-8758-4f0a-8829-99cea143b100/public]

    Input: edges = [[1,2],[1,3],[1,4],[3,4],[4,5]]

    Output: [3,4]

    Constraints:
    * `n == edges.length`
    * `3 <= n <= 1000`
    * `1 <= edges[i][0] < edges[i][1] <= edges.length`
    * There are no repeated edges and no self-loops in the input.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.findRedundantConnection([[1, 2], [1, 3], [3, 4], [2, 4]]) == [2, 4], "Test 1 Failed"
    assert sol.findRedundantConnection([[1, 2], [1, 3], [1, 4], [3, 4], [4, 5]]) == [3, 4], "Test 2 Failed"
    print("✓ All test cases passed!")
