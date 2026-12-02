"""
Problem:     085. Kth Smallest Integer in BST
Difficulty:  Medium
Link:        https://neetcode.io/problems/kth-smallest-integer-in-bst/question
Topic:       Trees (12 / 15) | NeetCode 150 (#85 / 150)
Tags:        Tree, Depth-First Search, Binary Search Tree, Binary Tree

Problem Statement:
    Given the `root` of a binary search tree, and an integer `k`, return the `kth` smallest value (1-indexed) in the tree.

    A binary search tree satisfies the following constraints:
    * The left subtree of every node contains only nodes with keys less than the node's key.
    * The right subtree of every node contains only nodes with keys greater than the node's key.
    * Both the left and right subtrees are also binary search trees.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/02eca3db-f72f-4277-7134-faec4f02e500/public]

    Input: root = [2,1,3], k = 1

    Output: 1

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/dca6c42d-2327-4036-f7f2-3e99d8203100/public]

    Input: root = [4,3,5,2,null], k = 4

    Output: 5

    Constraints:
    * `1 <= k <= The number of nodes in the tree <= 10,000`.
    * `0 <= Node.val <= 10,000`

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
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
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
    assert sol.kthSmallest(_build_tree([2, 1, 3]), 1) == 1, "Test 1 Failed"
    assert sol.kthSmallest(_build_tree([4, 3, 5, 2, None]), 4) == 5, "Test 2 Failed"
    print("✓ All test cases passed!")
