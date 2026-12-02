"""
Problem:     094. K Closest Points to Origin
Difficulty:  Medium
Link:        https://neetcode.io/problems/k-closest-points-to-origin/question
Topic:       Heap / Priority Queue (3 / 7) | NeetCode 150 (#94 / 150)
Tags:        Array, Math, Divide and Conquer, Geometry, Sorting, Heap (Priority Queue), Quickselect

Problem Statement:
    You are given an 2-D array `points` where `points[i] = [xi, yi]` represents the coordinates of a point on an X-Y axis plane. You are also given an integer `k`.

    Return the `k` closest points to the origin `(0, 0)`.

    The distance between two points is defined as the Euclidean distance (`sqrt((x1 - x2)^2 + (y1 - y2)^2))`.

    You may return the answer in any order. The answer is guaranteed to be unique(except for the order in which the points are returned.)

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/ffe90895-5c8e-47f1-6719-d5c0f656d700/public]

    Input: points = [[0,2],[2,2]], k = 1

    Output: [[0,2]]

    Explanation : The distance between `(0, 2)` and the origin `(0, 0)` is `2`. The distance between `(2, 2)` and the origin is `sqrt(2^2 + 2^2) = 2.82842`. So the closest point to the origin is `(0, 2)`.

    Example 2:

    Input: points = [[0,2],[2,0],[2,2]], k = 2

    Output: [[0,2],[2,0]]

    Explanation: The output `[2,0],[0,2]` would also be accepted.

    Constraints:
    * `1 <= k <= points.length <= 1000`
    * `-100 <= points[i][0], points[i][1] <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.kClosest([[0, 2], [2, 2]], 1)) == [[0, 2]], "Test 1 Failed"
    assert sorted(sol.kClosest([[0, 2], [2, 0], [2, 2]], 2)) == [[0, 2], [2, 0]], "Test 2 Failed"
    print("✓ All test cases passed!")
