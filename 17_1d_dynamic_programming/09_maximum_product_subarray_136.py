"""
Problem:     136. Maximum Product Subarray
Difficulty:  Medium
Link:        https://neetcode.io/problems/maximum-product-subarray/question
Topic:       1-D Dynamic Programming (9 / 12) | NeetCode 150 (#136 / 150)
Tags:        Array, Dynamic Programming

Problem Statement:
    Given an integer array `nums`, find a subarray that has the largest product, and return the product.

    A subarray is a contiguous non-empty sequence of elements within an array.

    You can assume the output will fit into a 32-bit integer.

    Note that the product of an array with a single element is the value of that element.

    Example 1:

    Input: nums = [2,4,-3,5]

    Output: 8

    Explanation: `[2,4]` has the largest product `8`.

    Example 2:

    Input: nums = [-3,0,-2]

    Output: 0

    Explanation: The result cannot be `6`, because `[-3,-2]` is not a subarray.

    Constraints:
    * `1 <= nums.length <= 20,000`
    * `-10 <= nums[i] <= 10`
    * The product of any subarray of `nums` is guaranteed to fit in a 32-bit integer.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.maxProduct([2, 4, -3, 5]) == 8, "Test 1 Failed"
    assert sol.maxProduct([-3, 0, -2]) == 0, "Test 2 Failed"
    print("✓ All test cases passed!")
