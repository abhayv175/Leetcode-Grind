"""
Problem:     087. Binary Tree Maximum Path Sum
Difficulty:  Hard
Link:        https://neetcode.io/problems/binary-tree-maximum-path-sum/question
Topic:       Trees (14 / 15) | NeetCode 150 (#87 / 150)
Tags:        Dynamic Programming, Tree, Depth-First Search, Binary Tree

Problem Statement:
    Given the `root` of a *non-empty* binary tree, return the maximum path sum of any *non-empty* path.

    A path in a binary tree is a sequence of nodes where each pair of adjacent nodes has an edge connecting them. A node can *not* appear in the sequence more than once. The path does *not* necessarily need to include the root.

    The path sum of a path is the sum of the node's values in the path.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/9896b041-9021-44c2-ab3e-5cff76adf100/public]

    Input: root = [1,2,3]

    Output: 6

    Explanation: The path is 2 -> 1 -> 3 with a sum of 2 + 1 + 3 = 6.

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/19ce1187-387e-4323-f2c9-1a317ab36200/public]

    Input: root = [-15,10,20,null,null,15,5,-5]

    Output: 40

    Explanation: The path is 15 -> 20 -> 5 with a sum of 15 + 20 + 5 = 40.

    Constraints:
    * `1 <= The number of nodes in the tree <= 30000`.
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
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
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
    assert sol.maxPathSum(_build_tree([1, 2, 3])) == 6, "Test 1 Failed"
    assert sol.maxPathSum(_build_tree([-15, 10, 20, None, None, 15, 5, -5])) == 40, "Test 2 Failed"
    print("✓ All test cases passed!")
