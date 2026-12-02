"""
Problem:     034. Reverse Linked List
Difficulty:  Easy
Link:        https://neetcode.io/problems/reverse-a-linked-list/question
Topic:       Linked List (1 / 11) | NeetCode 150 (#34 / 150)
Tags:        Linked List, Recursion

Problem Statement:
    Given the beginning of a singly linked list `head`, reverse the list, and return the new beginning of the list.

    Example 1:

    Input: head = [0,1,2,3]

    Output: [3,2,1,0]

    Example 2:

    Input: head = []

    Output: []

    Constraints:
    * `0 <= The length of the list <= 1000`.
    * `-1000 <= Node.val <= 1000`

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
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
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
    assert _to_list(sol.reverseList(_build_list([0, 1, 2, 3]))) == [3, 2, 1, 0], "Test 1 Failed"
    assert _to_list(sol.reverseList(_build_list([]))) == [], "Test 2 Failed"
    print("✓ All test cases passed!")
