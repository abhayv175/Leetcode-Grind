"""
Problem:     092. Kth Largest Element in a Stream
Difficulty:  Easy
Link:        https://neetcode.io/problems/kth-largest-integer-in-a-stream/question
Topic:       Heap / Priority Queue (1 / 7) | NeetCode 150 (#92 / 150)
Tags:        Tree, Design, Binary Search Tree, Heap (Priority Queue), Binary Tree, Data Stream

Problem Statement:
    Design a class to find the `kth` largest integer in a stream of values, including duplicates. E.g. the `2nd` largest from [1, 2, 3, 3] is `3`. The stream is not necessarily sorted.

    Implement the following methods:
    * `constructor(int k, int[] nums)` Initializes the object given an integer `k` and the stream of integers `nums`.
    * `int add(int val)` Adds the integer `val` to the stream and returns the `kth` largest integer in the stream.

    Example 1:

    Input:
    ["KthLargest", [3, [1, 2, 3, 3]], "add", [3], "add", [5], "add", [6], "add", [7], "add", [8]]

    Output:
    [null, 3, 3, 3, 5, 6]

    Explanation:
    KthLargest kthLargest = new KthLargest(3, [1, 2, 3, 3]);
    kthLargest.add(3);   // return 3
    kthLargest.add(5);   // return 3
    kthLargest.add(6);   // return 3
    kthLargest.add(7);   // return 5
    kthLargest.add(8);   // return 6

    Constraints:
    * `1 <= k <= 1000`
    * `0 <= nums.length <= 1000`
    * `-1000 <= nums[i] <= 1000`
    * `-1000 <= val <= 1000`
    * There will always be at least `k` integers in the stream when you search for the `kth` integer.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        pass
        

    def add(self, val: int) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    kth = KthLargest(3, [1, 2, 3, 3])
    assert kth.add(3) == 3, "Test 1 Failed"
    assert kth.add(5) == 3, "Test 2 Failed"
    assert kth.add(6) == 3, "Test 3 Failed"
    assert kth.add(7) == 5, "Test 4 Failed"
    assert kth.add(8) == 6, "Test 5 Failed"
    print("✓ All test cases passed!")
