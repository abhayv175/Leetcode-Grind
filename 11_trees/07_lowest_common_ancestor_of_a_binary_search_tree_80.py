"""
Problem:     080. Lowest Common Ancestor in Binary Search Tree
Difficulty:  Medium
Link:        https://neetcode.io/problems/lowest-common-ancestor-in-binary-search-tree/question
Topic:       Trees (7 / 15) | NeetCode 150 (#80 / 150)
Tags:        Tree, Depth-First Search, Binary Search Tree, Binary Tree

Problem Statement:
    Given a binary search tree (BST) where all node values are *unique*, and two nodes from the tree `p` and `q`, return the lowest common ancestor (LCA) of the two nodes.

    The lowest common ancestor between two nodes `p` and `q` is the lowest node in a tree `T` such that both `p` and `q` are descendants. The ancestor is allowed to be a descendant of itself.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/2080ee6a-3d27-4cd5-0db2-07672ead8200/public]

    Input: root = [5,3,8,1,4,7,9,null,2], p = 3, q = 8

    Output: 5

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/2080ee6a-3d27-4cd5-0db2-07672ead8200/public]

    Input: root = [5,3,8,1,4,7,9,null,2], p = 3, q = 4

    Output: 3

    Explanation: The LCA of nodes 3 and 4 is 3, since a node can be a descendant of itself.

    Constraints:
    * `2 <= The number of nodes in the tree <= 100`.
    * `-100 <= Node.val <= 100`
    * `p != q`
    * `p` and `q` will both exist in the BST.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


# Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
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

    def _find(root, val):
        if not root:
            return None
        if root.val == val:
            return root
        return _find(root.left, val) or _find(root.right, val)

    sol = Solution()
    t1 = _build_tree([5, 3, 8, 1, 4, 7, 9, None, 2])
    assert sol.lowestCommonAncestor(t1, _find(t1, 3), _find(t1, 8)).val == 5, "Test 1 Failed"
    assert sol.lowestCommonAncestor(t1, _find(t1, 3), _find(t1, 4)).val == 3, "Test 2 Failed"
    print("✓ All test cases passed!")
