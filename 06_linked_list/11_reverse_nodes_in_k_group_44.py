"""
Problem:     044. Reverse Nodes in K-Group
Difficulty:  Hard
Link:        https://neetcode.io/problems/reverse-nodes-in-k-group/question
Topic:       Linked List (11 / 11) | NeetCode 150 (#44 / 150)
Tags:        Linked List, Recursion

Problem Statement:
    You are given the head of a singly linked list `head` and a positive integer `k`.

    You must reverse the first `k` nodes in the linked list, and then reverse the next `k` nodes, and so on. If there are fewer than `k` nodes left, leave the nodes as they are.

    Return the modified list after reversing the nodes in each group of `k`.

    You are only allowed to modify the nodes' `next` pointers, not the values of the nodes.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/67cf2fff-f20a-4558-6091-c3e857f56e00/public]

    Input: head = [1,2,3,4,5,6], k = 3

    Output: [3,2,1,6,5,4]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/af843e59-df12-4c55-652b-6ddab0a92900/public]

    Input: head = [1,2,3,4,5], k = 3

    Output: [3,2,1,4,5]

    Constraints:
    * The length of the linked list is `n`.
    * `1 <= k <= n <= 5000`
    * `0 <= Node.val <= 100`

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
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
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
    assert _to_list(sol.reverseKGroup(_build_list([1, 2, 3, 4, 5, 6]), 3)) == [3, 2, 1, 6, 5, 4], "Test 1 Failed"
    assert _to_list(sol.reverseKGroup(_build_list([1, 2, 3, 4, 5]), 3)) == [3, 2, 1, 4, 5], "Test 2 Failed"
    print("✓ All test cases passed!")
