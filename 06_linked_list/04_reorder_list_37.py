"""
Problem:     037. Reorder Linked List
Difficulty:  Medium
Link:        https://neetcode.io/problems/reorder-linked-list/question
Topic:       Linked List (4 / 11) | NeetCode 150 (#37 / 150)
Tags:        Linked List, Two Pointers, Stack, Recursion

Problem Statement:
    You are given the head of a singly linked-list.

    The positions of a linked list of `length = 7` for example, can intially be represented as:

    `[0, 1, 2, 3, 4, 5, 6]`

    Reorder the nodes of the linked list to be in the following order:

    `[0, 6, 1, 5, 2, 4, 3]`

    In the general case, label the nodes by their original zero-based positions from `0` to `n - 1`. After reordering, those original positions appear in this order:

    `[0, n-1, 1, n-2, 2, n-3, ...]`

    These numbers represent node positions, not the values stored in the nodes.

    You may not modify the values in the list's nodes, but instead you must reorder the nodes themselves.

    Example 1:

    Input: head = [2,4,6,8]

    Output: [2,8,4,6]

    Example 2:

    Input: head = [2,4,6,8,10]

    Output: [2,10,4,8,6]

    Constraints:
    * `1 <= Length of the list <= 1000`.
    * `1 <= Node.val <= 1000`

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
    def reorderList(self, head: Optional[ListNode]) -> None:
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
    h1 = _build_list([2, 4, 6, 8])
    sol.reorderList(h1)
    assert _to_list(h1) == [2, 8, 4, 6], "Test 1 Failed"

    h2 = _build_list([2, 4, 6, 8, 10])
    sol.reorderList(h2)
    assert _to_list(h2) == [2, 10, 4, 8, 6], "Test 2 Failed"
    print("✓ All test cases passed!")
