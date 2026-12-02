"""
Problem:     117. Course Schedule II
Difficulty:  Medium
Link:        https://neetcode.io/problems/course-schedule-ii/question
Topic:       Graphs (9 / 13) | NeetCode 150 (#117 / 150)
Tags:        Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort

Problem Statement:
    You are given an array `prerequisites` where `prerequisites[i] = [a, b]` indicates that you must take course `b` first if you want to take course `a`.

    * For example, the pair `[0, 1]`, indicates that to take course `0` you have to first take course `1`.

    There are a total of `numCourses` courses you are required to take, labeled from `0` to `numCourses - 1`.

    Return a valid ordering of courses you can take to finish all courses. If there are many valid answers, return any of them. If it's not possible to finish all courses, return an empty array.

    Example 1:

    Input: numCourses = 3, prerequisites = [[1,0]]

    Output: [0,1,2]

    Explanation: We must ensure that course 0 is taken before course 1.

    Example 2:

    Input: numCourses = 3, prerequisites = [[0,1],[1,2],[2,0]]

    Output: []

    Explanation: It's impossible to finish all courses.

    Constraints:
    * `1 <= numCourses <= 1000`
    * `0 <= prerequisites.length <= 1000`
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
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    res1 = sol.findOrder(3, [[1, 0]])
    assert len(res1) == 3 and set(res1) == {0, 1, 2} and res1.index(0) < res1.index(1), "Test 1 Failed"
    assert sol.findOrder(3, [[0, 1], [1, 2], [2, 0]]) == [], "Test 2 Failed"
    print("✓ All test cases passed!")
