"""
Problem:     043. Merge K Sorted Linked Lists
Difficulty:  Hard
Link:        https://neetcode.io/problems/merge-k-sorted-linked-lists/question
Topic:       Linked List (10 / 11) | NeetCode 150 (#43 / 150)
Tags:        Linked List, Divide and Conquer, Heap (Priority Queue), Merge Sort

Problem Statement:
    You are given an array of `k` linked lists `lists`, where each list is sorted in ascending order.

    Return the sorted linked list that is the result of merging all of the individual linked lists.

    Example 1:

    Input: lists = [[1,2,4],[1,3,5],[3,6]]

    Output: [1,1,2,3,3,4,5,6]

    Example 2:

    Input: lists = []

    Output: []

    Example 3:

    Input: lists = [[]]

    Output: []

    Constraints:
    * `0 <= lists.length <= 10000`
    * `0 <= lists[i].length <= 500`
    * `-10000 <= lists[i][j] <= 10000`
    * `lists[i]` is sorted in ascending order.
    * The sum of `lists[i].length` will not exceed `10000`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List, Optional


# Definition for singly-linked list.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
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
    lists1 = [_build_list([1, 2, 4]), _build_list([1, 3, 5]), _build_list([3, 6])]
    assert _to_list(sol.mergeKLists(lists1)) == [1, 1, 2, 3, 3, 4, 5, 6], "Test 1 Failed"
    assert _to_list(sol.mergeKLists([])) == [], "Test 2 Failed"
    assert _to_list(sol.mergeKLists([_build_list([])])) == [], "Test 3 Failed"
    print("✓ All test cases passed!")
