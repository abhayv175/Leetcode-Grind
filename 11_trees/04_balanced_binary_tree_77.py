"""
Problem:     077. Balanced Binary Tree
Difficulty:  Easy
Link:        https://neetcode.io/problems/balanced-binary-tree/question
Topic:       Trees (4 / 15) | NeetCode 150 (#77 / 150)
Tags:        Tree, Depth-First Search, Binary Tree

Problem Statement:
    Given a binary tree, return `true` if it is height-balanced and `false` otherwise.

    A height-balanced binary tree is defined as a binary tree in which the left and right subtrees of every node differ in height by no more than 1.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/c19c3727-ea28-416c-3873-79ee75f2b400/public]

    Input: root = [1,2,3,null,null,4]

    Output: true

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/24fcc2da-e012-4f9e-856e-040f200f3c00/public]

    Input: root = [1,2,3,null,null,4,null,5]

    Output: false

    Example 3:

    Input: root = []

    Output: true

    Constraints:
    * The number of nodes in the tree is in the range `[0, 1000]`.
    * `-1000 <= Node.val <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import Optional


# Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    from collections import deque

    def _build_tree(vals):
        if not vals:
            return None
        root = TreeNode(vals[0])
        q = deque([root])
        i = 1
        while q and i < len(vals):
            node = q.popleft()
            if i < len(vals) and vals[i] is not None:
                node.left = TreeNode(vals[i])
                q.append(node.left)
            i += 1
            if i < len(vals) and vals[i] is not None:
                node.right = TreeNode(vals[i])
                q.append(node.right)
            i += 1
        return root

    def _tree_to_list(root):
        if not root:
            return []
        res, q = [], deque([root])
        while q:
            node = q.popleft()
            if node:
                res.append(node.val)
                q.append(node.left)
                q.append(node.right)
            else:
                res.append(None)
        while res and res[-1] is None:
            res.pop()
        return res

    sol = Solution()
    assert sol.isBalanced(_build_tree([1, 2, 3, None, None, 4])) is True, "Test 1 Failed"
    assert sol.isBalanced(_build_tree([1, 2, 3, None, None, 4, None, 5])) is False, "Test 2 Failed"
    assert sol.isBalanced(_build_tree([])) is True, "Test 3 Failed"
    print("✓ All test cases passed!")
