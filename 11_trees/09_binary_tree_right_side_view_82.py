"""
Problem:     082. Binary Tree Right Side View
Difficulty:  Medium
Link:        https://neetcode.io/problems/binary-tree-right-side-view/question
Topic:       Trees (9 / 15) | NeetCode 150 (#82 / 150)
Tags:        Tree, Depth-First Search, Breadth-First Search, Binary Tree

Problem Statement:
    You are given the `root` of a binary tree. Return only the values of the nodes that are visible from the right side of the tree, ordered from top to bottom.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/10f2e260-d7a8-4f46-a685-a7de5afd6d00/public]

    Input: root = [1,2,3,null,4,null,5]

    Output: [1,3,5]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/df99b5b2-a3b4-44a0-227d-5bb9ca6fd600/public]

    Input: root = [1,2,3,4,null,null,null,5]

    Output: [1,3,4,5]

    Example 3:

    Input: root = [1,null,2]

    Output: [1,2]

    Example 4:

    Input: root = []

    Output: []

    Constraints:
    * `0 <= number of nodes in the tree <= 100`
    * `-100 <= Node.val <= 100`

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
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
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
    assert sol.rightSideView(_build_tree([1, 2, 3, None, 4, None, 5])) == [1, 3, 5], "Test 1 Failed"
    assert sol.rightSideView(_build_tree([1, 2, 3, 4, None, None, None, 5])) == [1, 3, 4, 5], "Test 2 Failed"
    assert sol.rightSideView(_build_tree([1, None, 2])) == [1, 2], "Test 3 Failed"
    assert sol.rightSideView(_build_tree([])) == [], "Test 4 Failed"
    print("✓ All test cases passed!")
