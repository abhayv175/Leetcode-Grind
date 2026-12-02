"""
Problem:     083. Count Good Nodes in Binary Tree
Difficulty:  Medium
Link:        https://neetcode.io/problems/count-good-nodes-in-binary-tree/question
Topic:       Trees (10 / 15) | NeetCode 150 (#83 / 150)
Tags:        Tree, Depth-First Search, Breadth-First Search, Binary Tree

Problem Statement:
    Within a binary tree, a node `x` is considered good if the path from the root of the tree to the node `x` contains no nodes with a value greater than the value of node `x`

    Given the root of a binary tree `root`, return the number of good nodes within the tree.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/9bf374f1-71fe-469e-2840-5d223d9d1b00/public]

    Input: root = [2,1,1,3,null,1,5]

    Output: 3

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/8df65da7-abac-4948-9a92-0bc7a8dda100/public]

    Example 2:

    Input: root = [1,2,-1,3,4]

    Output: 4

    Constraints:
    * `1 <= number of nodes in the tree <= 100,000`
    * `-100 <= Node.val <= 100`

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
    def goodNodes(self, root: TreeNode) -> int:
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
    assert sol.goodNodes(_build_tree([2, 1, 1, 3, None, 1, 5])) == 3, "Test 1 Failed"
    assert sol.goodNodes(_build_tree([1, 2, -1, 3, 4])) == 4, "Test 2 Failed"
    print("✓ All test cases passed!")
