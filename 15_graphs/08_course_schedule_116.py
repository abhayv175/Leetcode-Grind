"""
Problem:     116. Course Schedule
Difficulty:  Medium
Link:        https://neetcode.io/problems/course-schedule/question
Topic:       Graphs (8 / 13) | NeetCode 150 (#116 / 150)
Tags:        Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort

Problem Statement:
    You are given an array `prerequisites` where `prerequisites[i] = [a, b]` indicates that you must take course `b` first if you want to take course `a`.

    The pair `[0, 1]`, indicates that must take course `1` before taking course `0`.

    There are a total of `numCourses` courses you are required to take, labeled from `0` to `numCourses - 1`.

    Return `true` if it is possible to finish all courses, otherwise return `false`.

    Example 1:

    Input: numCourses = 2, prerequisites = [[0,1]]

    Output: true

    Explanation: First take course `1` (no prerequisites) and then take course `0`.

    Example 2:

    Input: numCourses = 2, prerequisites = [[0,1],[1,0]]

    Output: false

    Explanation: In order to take course `1` you must take course `0`, and to take course `0` you must take course `1`. So it is impossible.

    Constraints:
    * `1 <= numCourses <= 1000`
    * `0 <= prerequisites.length <= 1000`
    * `prerequisites[i].length == 2`
    * `0 <= a[i], b[i] < numCourses`
    * All `prerequisite` pairs are unique.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.canFinish(2, [[0, 1]]) is True, "Test 1 Failed"
    assert sol.canFinish(2, [[0, 1], [1, 0]]) is False, "Test 2 Failed"
    print("✓ All test cases passed!")
