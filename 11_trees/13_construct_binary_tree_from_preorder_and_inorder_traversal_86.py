"""
Problem:     086. Construct Binary Tree from Preorder and Inorder Traversal
Difficulty:  Medium
Link:        https://neetcode.io/problems/binary-tree-from-preorder-and-inorder-traversal/question
Topic:       Trees (13 / 15) | NeetCode 150 (#86 / 150)
Tags:        Array, Hash Table, Divide and Conquer, Tree, Binary Tree

Problem Statement:
    You are given two integer arrays `preorder` and `inorder`.

    * `preorder` is the preorder traversal of a binary tree
    * `inorder` is the inorder traversal of the same tree
    * Both arrays are of the same size and consist of unique values.

    Rebuild the binary tree from the preorder and inorder traversals and return its root.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/938c14d3-6669-47ab-924b-a1a08640f200/public]

    Input: preorder = [1,2,3,4], inorder = [2,1,3,4]

    Output: [1,2,3,null,null,null,4]

    Example 2:

    Input: preorder = [1], inorder = [1]

    Output: [1]

    Constraints:
    * `1 <= inorder.length <= 2001`.
    * `inorder.length == preorder.length`
    * `-1000 <= preorder[i], inorder[i] <= 1000`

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
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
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
    assert _tree_to_list(sol.buildTree([1, 2, 3, 4], [2, 1, 3, 4])) == [1, 2, 3, None, None, None, 4], "Test 1 Failed"
    assert _tree_to_list(sol.buildTree([1], [1])) == [1], "Test 2 Failed"
    print("✓ All test cases passed!")
