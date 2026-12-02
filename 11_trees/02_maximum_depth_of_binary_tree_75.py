"""
Problem:     075. Maximum Depth of Binary Tree
Difficulty:  Easy
Link:        https://neetcode.io/problems/depth-of-binary-tree/question
Topic:       Trees (2 / 15) | NeetCode 150 (#75 / 150)
Tags:        Tree, Depth-First Search, Breadth-First Search, Binary Tree

Problem Statement:
    Given the `root` of a binary tree, return its depth.

    The depth of a binary tree is defined as the number of nodes along the longest path from the root node down to the farthest leaf node.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/5ea6da77-7e43-43e0-dd9d-e879ca0b1600/public]

    Input: root = [1,2,3,null,null,4]

    Output: 3

    Example 2:

    Input: root = []

    Output: 0

    Constraints:
    * `0 <= The number of nodes in the tree <= 100`.
    * `-100 <= Node.val <= 100`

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
    def maxDepth(self, root: Optional[TreeNode]) -> int:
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
    assert sol.maxDepth(_build_tree([1, 2, 3, None, None, 4])) == 3, "Test 1 Failed"
    assert sol.maxDepth(_build_tree([])) == 0, "Test 2 Failed"
    print("✓ All test cases passed!")
