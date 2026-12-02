"""
Problem:     040. Add Two Numbers
Difficulty:  Medium
Link:        https://neetcode.io/problems/add-two-numbers/question
Topic:       Linked List (7 / 11) | NeetCode 150 (#40 / 150)
Tags:        Linked List, Math, Recursion

Problem Statement:
    You are given two non-empty linked lists, `l1` and `l2`, where each represents a non-negative integer.

    The digits are stored in reverse order, e.g. the number 321 is represented as `1 -> 2 -> 3 ->` in the linked list.

    Each of the nodes contains a single digit. You may assume the two numbers do not contain any leading zero, except the number `0` itself.

    Return the sum of the two numbers as a linked list.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/fee72e19-6a21-45a5-365e-3cb45aba9700/public]

    Input: l1 = [1,2,3], l2 = [4,5,6]

    Output: [5,7,9]

    Explanation: 321 + 654 = 975.

    Example 2:

    Input: l1 = [9], l2 = [9]

    Output: [8,1]

    Constraints:
    * `1 <= l1.length, l2.length <= 100`.
    * `0 <= Node.val <= 9`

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
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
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
    assert _to_list(sol.addTwoNumbers(_build_list([1, 2, 3]), _build_list([4, 5, 6]))) == [5, 7, 9], "Test 1 Failed"
    assert _to_list(sol.addTwoNumbers(_build_list([9]), _build_list([9]))) == [8, 1], "Test 2 Failed"
    print("✓ All test cases passed!")
