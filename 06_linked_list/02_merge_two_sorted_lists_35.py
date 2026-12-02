"""
Problem:     035. Merge Two Sorted Linked Lists
Difficulty:  Easy
Link:        https://neetcode.io/problems/merge-two-sorted-linked-lists/question
Topic:       Linked List (2 / 11) | NeetCode 150 (#35 / 150)
Tags:        Linked List, Recursion

Problem Statement:
    You are given the heads of two sorted linked lists `list1` and `list2`.

    Merge the two lists into one sorted linked list and return the head of the new sorted linked list.

    The new list should be made up of nodes from `list1` and `list2`.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/51adfea9-493a-4abb-ece7-fbb359d1c800/public]

    Input: list1 = [1,2,4], list2 = [1,3,5]

    Output: [1,1,2,3,4,5]

    Example 2:

    Input: list1 = [], list2 = [1,2]

    Output: [1,2]

    Example 3:

    Input: list1 = [], list2 = []

    Output: []

    Constraints:
    * `0 <= The length of the each list <= 100`.
    * `-100 <= Node.val <= 100`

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
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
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
    assert _to_list(sol.mergeTwoLists(_build_list([1, 2, 4]), _build_list([1, 3, 5]))) == [1, 1, 2, 3, 4, 5], "Test 1 Failed"
    assert _to_list(sol.mergeTwoLists(_build_list([]), _build_list([1, 2]))) == [1, 2], "Test 2 Failed"
    assert _to_list(sol.mergeTwoLists(_build_list([]), _build_list([]))) == [], "Test 3 Failed"
    print("✓ All test cases passed!")
