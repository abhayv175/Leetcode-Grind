"""
Problem:     039. Copy Linked List with Random Pointer
Difficulty:  Medium
Link:        https://neetcode.io/problems/copy-linked-list-with-random-pointer/question
Topic:       Linked List (6 / 11) | NeetCode 150 (#39 / 150)
Tags:        Hash Table, Linked List

Problem Statement:
    You are given the head of a linked list of length `n`. Unlike a singly linked list, each node contains an additional pointer `random`, which may point to any node in the list, or `null`.

    Create a deep copy of the list.

    The deep copy should consist of exactly `n` new nodes, each including:
    * The original value `val` of the copied node
    * A `next` pointer to the new node corresponding to the `next` pointer of the original node
    * A `random` pointer to the new node corresponding to the `random` pointer of the original node

    Note: None of the pointers in the new list should point to nodes in the original list.

    *Return the head of the copied linked list.*

    In the examples, the linked list is represented as a list of `n` nodes. Each node is represented as a pair of `[val, random_index]` where `random_index` is the index of the node (0-indexed) that the `random` pointer points to, or `null` if it does not point to any node.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/5a5c2bdd-51e2-4795-4544-096af4b6cc00/public]

    Input: head = [[3,null],[7,3],[4,0],[5,1]]

    Output: [[3,null],[7,3],[4,0],[5,1]]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/6e56fa98-cf1e-4ca6-18d4-716dac4ba900/public]

    Input: head = [[1,null],[2,2],[3,2]]

    Output: [[1,null],[2,2],[3,2]]

    Constraints:
    * `0 <= n <= 100`
    * `-100 <= Node.val <= 100`
    * Node values are not guaranteed to be unique.
    * `random` is `null` or is pointing to some node in the linked list.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import Optional


# Definition for a Node.

class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        pass


# Local Test Harness
if __name__ == "__main__":
    def _build_random_list(spec):
        if not spec:
            return None
        nodes = [Node(val) for val, _ in spec]
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i + 1]
        for i, (_, r_idx) in enumerate(spec):
            if r_idx is not None:
                nodes[i].random = nodes[r_idx]
        return nodes[0]

    def _to_random_spec(head):
        nodes = []
        idx_map = {}
        cur = head
        while cur:
            idx_map[id(cur)] = len(nodes)
            nodes.append(cur)
            cur = cur.next
        return [[n.val, idx_map[id(n.random)] if n.random is not None else None] for n in nodes]

    sol = Solution()
    spec1 = [[3, None], [7, 3], [4, 0], [5, 1]]
    h1 = _build_random_list(spec1)
    c1 = sol.copyRandomList(h1)
    assert c1 is not h1 and _to_random_spec(c1) == spec1, "Test 1 Failed"

    spec2 = [[1, None], [2, 2], [3, 2]]
    c2 = sol.copyRandomList(_build_random_list(spec2))
    assert _to_random_spec(c2) == spec2, "Test 2 Failed"
    print("✓ All test cases passed!")
