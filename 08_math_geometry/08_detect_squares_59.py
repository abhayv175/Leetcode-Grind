"""
Problem:     059. Detect Squares
Difficulty:  Medium
Link:        https://neetcode.io/problems/count-squares/question
Topic:       Math & Geometry (8 / 8) | NeetCode 150 (#59 / 150)
Tags:        Array, Hash Table, Design, Counting

Problem Statement:
    You are given a stream of points consisting of x-y coordinates on a 2-D plane. Points can be added and queried as follows:

    * Add - new points can be added to the stream into a data structure. Duplicate points are allowed and should be treated as separate points.
    * Query - Given a single query point, count the number of ways to choose three additional points from the data structure such that the three points and the query point form a square. The square must have all sides parallel to the x-axis and y-axis, i.e. no diagonal squares are allowed. Recall that a square must have four equal sides.

    Implement the `CountSquares` class:
    * `CountSquares()` Initializes the object.
    * `void add(int[] point)` Adds a new point `point = [x, y]`.
    * `int count(int[] point)` Counts the number of ways to form valid squares with point `point = [x, y]` as described above.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/4ff69d9c-cd7d-43fa-bad1-e718fc207600/public]

    Input:
    ["CountSquares", "add", [[1, 1]], "add", [[2, 2]], "add", [[1, 2]], "count", [[2, 1]], "count", [[3, 3]], "add", [[2, 2]], "count", [[2, 1]]]

    Output:
    [null, null, null, null, 1, 0, null, 2]

    Explanation:
    CountSquares countSquares = new CountSquares();
    countSquares.add([1, 1]);
    countSquares.add([2, 2]);
    countSquares.add([1, 2]);

    countSquares.count([2, 1]);   // return 1.
    countSquares.count([3, 3]);   // return 0.
    countSquares.add([2, 2]);     // Duplicate points are allowed.
    countSquares.count([2, 1]);   // return 2.

    Constraints:
    * `point.length == 2`
    * `0 <= x, y <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class CountSquares:

    def __init__(self):
        pass
        

    def add(self, point: List[int]) -> None:
        pass
        

    def count(self, point: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    cs = CountSquares()
    cs.add([1, 1])
    cs.add([2, 2])
    cs.add([1, 2])
    assert cs.count([2, 1]) == 1, "Test 1 Failed"
    assert cs.count([3, 3]) == 0, "Test 2 Failed"
    cs.add([2, 2])
    assert cs.count([2, 1]) == 2, "Test 3 Failed"
    print("✓ All test cases passed!")
