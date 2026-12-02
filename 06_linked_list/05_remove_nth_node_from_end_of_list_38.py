"""
Problem:     038. Remove Nth Node From End of List
Difficulty:  Medium
Link:        https://neetcode.io/problems/remove-node-from-end-of-linked-list/question
Topic:       Linked List (5 / 11) | NeetCode 150 (#38 / 150)
Tags:        Linked List, Two Pointers

Problem Statement:
    Given the `head` of a linked list and an integer `n`, remove the `nth` node from the end of the list and return its head.

    Example 1:

    Input: head = [1,2,3,4], n = 2

    Output: [1,2,4]

    Example 2:

    Input: head = [5], n = 1

    Output: []

    Example 3:

    Input: head = [1,2], n = 2

    Output: [2]

    Constraints:
    * The number of nodes in the list is `sz`.
    * `1 <= sz <= 30`
    * `0 <= Node.val <= 100`
    * `1 <= n <= sz`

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
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        pass


# Local Test Harness
if __name__ == "__main__":
    def _build_list(vals):
        dummy = ListNode(0)
        cur = dummy
        for v in vals:
            cur.next = ListNode(v)
            cur = cur.next
        return dummy.next

    def _to_list(head):
        res = []
        while head:
            res.append(head.val)
            head = head.next
        return res

    sol = Solution()
    assert _to_list(sol.removeNthFromEnd(_build_list([1, 2, 3, 4]), 2)) == [1, 2, 4], "Test 1 Failed"
    assert _to_list(sol.removeNthFromEnd(_build_list([5]), 1)) == [], "Test 2 Failed"
    assert _to_list(sol.removeNthFromEnd(_build_list([1, 2]), 2)) == [2], "Test 3 Failed"
    print("✓ All test cases passed!")
