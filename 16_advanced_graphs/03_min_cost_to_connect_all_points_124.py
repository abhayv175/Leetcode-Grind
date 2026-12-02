"""
Problem:     124. Min Cost to Connect Points
Difficulty:  Medium
Link:        https://neetcode.io/problems/min-cost-to-connect-points/question
Topic:       Advanced Graphs (3 / 6) | NeetCode 150 (#124 / 150)
Tags:        Array, Union Find, Graph Theory, Minimum Spanning Tree

Problem Statement:
    You are given a 2-D integer array `points`, where `points[i] = [xi, yi]`. Each `points[i]` represents a distinct point on a 2-D plane.

    The cost of connecting two points `[xi, yi]` and `[xj, yj]` is the manhattan distance between the two points, i.e. `|xi - xj| + |yi - yj|`.

    Return the minimum cost to connect all points together, such that there exists exactly one path between each pair of points.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/e0cd5270-73b5-42d4-3c3f-5451f795ca00/public]

    Input: points = [[0,0],[2,2],[3,3],[2,4],[4,2]]

    Output: 10

    Constraints:
    * `1 <= points.length <= 1000`
    * `-1,000,000 <= xi, yi <= 1,000,000`
    * All pairs `(xi, yi)` are distinct.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.minCostConnectPoints([[0, 0], [2, 2], [3, 3], [2, 4], [4, 2]]) == 10, "Test 1 Failed"
    print("✓ All test cases passed!")
