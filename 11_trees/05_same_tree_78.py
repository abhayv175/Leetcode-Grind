"""
Problem:     078. Same Binary Tree
Difficulty:  Easy
Link:        https://neetcode.io/problems/same-binary-tree/question
Topic:       Trees (5 / 15) | NeetCode 150 (#78 / 150)
Tags:        Tree, Depth-First Search, Breadth-First Search, Binary Tree

Problem Statement:
    Given the roots of two binary trees `p` and `q`, return `true` if the trees are equivalent, otherwise return `false`.

    Two binary trees are considered equivalent if they share the exact same structure and the nodes have the same values.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/e78fc10c-4692-471f-5261-61e9be4f3a00/public]

    Input: p = [1,2,3], q = [1,2,3]

    Output: true

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/0b0ee764-c643-46ff-cb3f-86ce8b58ab00/public]

    Input: p = [4,7], q = [4,null,7]

    Output: false

    Example 3:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/4d811f95-0488-490b-1f4f-fc5489df0f00/public]

    Input: p = [1,2,3], q = [1,3,2]

    Output: false

    Constraints:
    * `0 <= The number of nodes in both trees <= 100`.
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
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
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
    assert sol.isSameTree(_build_tree([1, 2, 3]), _build_tree([1, 2, 3])) is True, "Test 1 Failed"
    assert sol.isSameTree(_build_tree([4, 7]), _build_tree([4, None, 7])) is False, "Test 2 Failed"
    assert sol.isSameTree(_build_tree([1, 2, 3]), _build_tree([1, 3, 2])) is False, "Test 3 Failed"
    print("✓ All test cases passed!")
