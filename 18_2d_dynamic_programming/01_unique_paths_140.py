"""
Problem:     140. Unique Paths
Difficulty:  Medium
Link:        https://neetcode.io/problems/count-paths/question
Topic:       2-D Dynamic Programming (1 / 11) | NeetCode 150 (#140 / 150)
Tags:        Math, Dynamic Programming, Combinatorics

Problem Statement:
    There is an `m x n` grid where you are allowed to move either down or to the right at any point in time.

    Given the two integers `m` and `n`, return the number of possible unique paths that can be taken from the top-left corner of the grid (`grid[0][0]`) to the bottom-right corner (`grid[m - 1][n - 1]`).

    You may assume the output will fit in a 32-bit integer.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/7eddce4e-2fc4-4c3a-bb0f-9d1060243500/public]

    Input: m = 3, n = 6

    Output: 21

    Example 2:

    Input: m = 3, n = 3

    Output: 6

    Constraints:
    * `1 <= m, n <= 100`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.uniquePaths(3, 6) == 21, "Test 1 Failed"
    assert sol.uniquePaths(3, 3) == 6, "Test 2 Failed"
    print("✓ All test cases passed!")
