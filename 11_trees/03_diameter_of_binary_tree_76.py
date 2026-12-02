"""
Problem:     076. Diameter of Binary Tree
Difficulty:  Easy
Link:        https://neetcode.io/problems/binary-tree-diameter/question
Topic:       Trees (3 / 15) | NeetCode 150 (#76 / 150)
Tags:        Tree, Depth-First Search, Binary Tree

Problem Statement:
    The diameter of a binary tree is defined as the length of the longest path between *any two nodes within the tree*. The path does not necessarily have to pass through the root.

    The length of a path between two nodes in a binary tree is the number of edges between the nodes. Note that the path can *not* include the same node twice.

    Given the root of a binary tree `root`, return the diameter of the tree.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/90e1d7a0-4322-4c5d-c59b-dde2bf92bb00/public]

    Input: root = [1,null,2,3,4,5]

    Output: 3

    Explanation: 3 is the length of the path `[1,2,3,5]` or `[5,3,2,4]`.

    Example 2:

    Input: root = [1,2,3]

    Output: 2

    Constraints:
    * `1 <= number of nodes in the tree <= 100`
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
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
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
    assert sol.diameterOfBinaryTree(_build_tree([1, None, 2, 3, 4, 5])) == 3, "Test 1 Failed"
    assert sol.diameterOfBinaryTree(_build_tree([1, 2, 3])) == 2, "Test 2 Failed"
    print("✓ All test cases passed!")
