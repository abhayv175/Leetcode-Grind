"""
Problem:     081. Binary Tree Level Order Traversal
Difficulty:  Medium
Link:        https://neetcode.io/problems/level-order-traversal-of-binary-tree/question
Topic:       Trees (8 / 15) | NeetCode 150 (#81 / 150)
Tags:        Tree, Breadth-First Search, Binary Tree

Problem Statement:
    Given a binary tree `root`, return the level order traversal of it as a nested list, where each sublist contains the values of nodes at a particular level in the tree, from left to right.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/a4639809-0754-4eda-221f-a4cd58bd9c00/public]

    Input: root = [1,2,3,4,5,6,7]

    Output: [[1],[2,3],[4,5,6,7]]

    Example 2:

    Input: root = [1]

    Output: [[1]]

    Example 3:

    Input: root = []

    Output: []

    Constraints:
    * `0 <= The number of nodes in the tree <= 2000`.
    * `-1000 <= Node.val <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List, Optional


# Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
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
    assert sol.levelOrder(_build_tree([1, 2, 3, 4, 5, 6, 7])) == [[1], [2, 3], [4, 5, 6, 7]], "Test 1 Failed"
    assert sol.levelOrder(_build_tree([1])) == [[1]], "Test 2 Failed"
    assert sol.levelOrder(_build_tree([])) == [], "Test 3 Failed"
    print("✓ All test cases passed!")
