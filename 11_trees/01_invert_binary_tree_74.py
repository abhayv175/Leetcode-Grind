"""
Problem:     074. Invert Binary Tree
Difficulty:  Easy
Link:        https://neetcode.io/problems/invert-a-binary-tree/question
Topic:       Trees (1 / 15) | NeetCode 150 (#74 / 150)
Tags:        Tree, Depth-First Search, Breadth-First Search, Binary Tree

Problem Statement:
    You are given the root of a binary tree `root`. Invert the binary tree and return its root.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/ac124ee6-207f-41f6-3aaa-dfb35815f200/public]

    Input: root = [1,2,3,4,5,6,7]

    Output: [1,3,2,7,6,5,4]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/e39e8d4f-9946-4f99-ee3d-0d4df08d4d00/public]

    Input: root = [3,2,1]

    Output: [3,1,2]

    Example 3:

    Input: root = []

    Output: []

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
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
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
    assert _tree_to_list(sol.invertTree(_build_tree([1, 2, 3, 4, 5, 6, 7]))) == [1, 3, 2, 7, 6, 5, 4], "Test 1 Failed"
    assert _tree_to_list(sol.invertTree(_build_tree([3, 2, 1]))) == [3, 1, 2], "Test 2 Failed"
    assert _tree_to_list(sol.invertTree(_build_tree([]))) == [], "Test 3 Failed"
    print("✓ All test cases passed!")
