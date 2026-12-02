"""
Problem:     020. Sliding Window Maximum
Difficulty:  Hard
Link:        https://neetcode.io/problems/sliding-window-maximum/question
Topic:       Sliding Window (6 / 6) | NeetCode 150 (#20 / 150)
Tags:        Array, Queue, Sliding Window, Heap (Priority Queue), Monotonic Queue

Problem Statement:
    You are given an array of integers `nums` and an integer `k`. There is a sliding window of size `k` that starts at the left edge of the array. The window slides one position to the right until it reaches the right edge of the array.

    Return a list that contains the maximum element in the window at each step.

    Example 1:

    Input: nums = [1,2,1,0,4,2,6], k = 3

    Output: [2,2,4,4,6]

    Explanation:
    Window position            Max
    ---------------           -----
    [1  2  1] 0  4  2  6        2
     1 [2  1  0] 4  2  6        2
     1  2 [1  0  4] 2  6        4
     1  2  1 [0  4  2] 6        4
     1  2  1  0 [4  2  6]       6

    Constraints:
    * `1 <= nums.length <= 100,000`
    * `-10,000 <= nums[i] <= 10,000`
    * `1 <= k <= nums.length`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSlidingWindow([1, 2, 1, 0, 4, 2, 6], 3) == [2, 2, 4, 4, 6], "Test 1 Failed"
    print("✓ All test cases passed!")
