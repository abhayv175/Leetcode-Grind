"""
Problem:     036. Linked List Cycle Detection
Difficulty:  Easy
Link:        https://neetcode.io/problems/linked-list-cycle-detection/question
Topic:       Linked List (3 / 11) | NeetCode 150 (#36 / 150)
Tags:        Hash Table, Linked List, Two Pointers

Problem Statement:
    Given the beginning of a linked list `head`, return `true` if there is a cycle in the linked list. Otherwise, return `false`.

    There is a cycle in a linked list if at least one node in the list can be visited again by following the `next` pointer.

    Internally, `index` determines the index of the beginning of the cycle, if it exists. The tail node of the list will set it's `next` pointer to the `index-th` node. If `index = -1`, then the tail node points to `null` and no cycle exists.

    Note: `index` is not given to you as a parameter.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/3ecdbcfc-70fc-429a-4654-cf4f6a7dbe00/public]

    Input: head = [1,2,3,4], index = 1

    Output: true

    Explanation: There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/89e6716c-9f65-46da-d7b2-f04a93269700/public]

    Input: head = [1,2], index = -1

    Output: false

    Constraints:
    * `0 <= Length of the list <= 1000`.
    * `-1000 <= Node.val <= 1000`
    * `index` is `-1` or a valid index in the linked list.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import Optional


# Definition for singly-linked list.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    def _build_cycle_list(vals, index):
        nodes = [ListNode(v) for v in vals]
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i + 1]
        if nodes and index >= 0:
            nodes[-1].next = nodes[index]
        return nodes[0] if nodes else None

    sol = Solution()
    assert sol.hasCycle(_build_cycle_list([1, 2, 3, 4], 1)) is True, "Test 1 Failed"
    assert sol.hasCycle(_build_cycle_list([1, 2], -1)) is False, "Test 2 Failed"
    print("✓ All test cases passed!")
