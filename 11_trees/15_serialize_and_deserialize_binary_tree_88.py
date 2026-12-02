"""
Problem:     088. Serialize and Deserialize Binary Tree
Difficulty:  Hard
Link:        https://neetcode.io/problems/serialize-and-deserialize-binary-tree/question
Topic:       Trees (15 / 15) | NeetCode 150 (#88 / 150)
Tags:        String, Tree, Depth-First Search, Breadth-First Search, Design, Binary Tree

Problem Statement:
    Implement an algorithm to serialize and deserialize a binary tree.

    Serialization is the process of converting an in-memory structure into a sequence of bits so that it can be stored or sent across a network to be reconstructed later in another computer environment.

    You just need to ensure that a binary tree can be serialized to a string and this string can be deserialized to the original tree structure. There is no additional restriction on how your serialization/deserialization algorithm should work.

    Note: The input/output format in the examples is the same as how NeetCode serializes a binary tree. You do not necessarily need to follow this format.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/a9dfb17f-70e9-42a3-ba97-33cfd82f6100/public]

    Input: root = [1,2,3,null,null,4,5]

    Output: [1,2,3,null,null,4,5]

    Example 2:

    Input: root = []

    Output: []

    Constraints:
    * `0 <= The number of nodes in the tree <= 10,000`.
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

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        pass

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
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

    ser = Codec()
    deser = Codec()
    t1 = _build_tree([1, 2, 3, None, None, 4, 5])
    assert _tree_to_list(deser.deserialize(ser.serialize(t1))) == [1, 2, 3, None, None, 4, 5], "Test 1 Failed"
    t2 = _build_tree([])
    assert _tree_to_list(deser.deserialize(ser.serialize(t2))) == [], "Test 2 Failed"
    print("✓ All test cases passed!")
