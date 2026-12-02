"""
Problem:     079. Subtree of Another Tree
Difficulty:  Easy
Link:        https://neetcode.io/problems/subtree-of-a-binary-tree/question
Topic:       Trees (6 / 15) | NeetCode 150 (#79 / 150)
Tags:        Tree, Depth-First Search, String Matching, Binary Tree, Hash Function

Problem Statement:
    Given the roots of two binary trees `root` and `subRoot`, return `true` if there is a subtree of `root` with the same structure and node values of `subRoot` and `false` otherwise.

    A subtree of a binary tree `tree` is a tree that consists of a node in `tree` and all of this node's descendants. The tree `tree` could also be considered as a subtree of itself.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/2991a77a-9664-46ed-528d-019e392f7400/public]

    Input: root = [1,2,3,4,5], subRoot = [2,4,5]

    Output: true

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/ae6114cb-23a0-457f-c441-0a82b7a58500/public]

    Input: root = [1,2,3,4,5,null,null,6], subRoot = [2,4,5]

    Output: false

    Constraints:
    * The number of nodes in the `root` tree is in the range `[1, 2000]`.
    * The number of nodes in the `subRoot` tree is in the range `[1, 1000]`.
    * `-10^4 <= root.val <= 10^4`
    * `-10^4 <= subRoot.val <= 10^4`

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
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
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
    assert sol.isSubtree(_build_tree([1, 2, 3, 4, 5]), _build_tree([2, 4, 5])) is True, "Test 1 Failed"
    assert sol.isSubtree(_build_tree([1, 2, 3, 4, 5, None, None, 6]), _build_tree([2, 4, 5])) is False, "Test 2 Failed"
    print("✓ All test cases passed!")
