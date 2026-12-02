"""
Problem:     084. Valid Binary Search Tree
Difficulty:  Medium
Link:        https://neetcode.io/problems/valid-binary-search-tree/question
Topic:       Trees (11 / 15) | NeetCode 150 (#84 / 150)
Tags:        Tree, Depth-First Search, Binary Search Tree, Binary Tree

Problem Statement:
    Given the `root` of a binary tree, return `true` if it is a valid binary search tree, otherwise return `false`.

    A valid binary search tree satisfies the following constraints:
    * The left subtree of every node contains only nodes with keys less than the node's key.
    * The right subtree of every node contains only nodes with keys greater than the node's key.
    * Both the left and right subtrees are also binary search trees.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/18f9a316-8dc2-4e11-d304-51204454ac00/public]

    Input: root = [2,1,3]

    Output: true

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/6f14cb8d-efad-4221-2beb-fba2b19c8a00/public]

    Input: root = [1,2,3]

    Output: false

    Explanation: The root node's value is 1 but its left child's value is 2 which is greater than 1.

    Constraints:
    * `1 <= The number of nodes in the tree <= 10000`.
    * `-1000000000 <= Node.val <= 1000000000`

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
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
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
    assert sol.isValidBST(_build_tree([2, 1, 3])) is True, "Test 1 Failed"
    assert sol.isValidBST(_build_tree([1, 2, 3])) is False, "Test 2 Failed"
    print("✓ All test cases passed!")
