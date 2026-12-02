"""
Problem:     111. Clone Graph
Difficulty:  Medium
Link:        https://neetcode.io/problems/clone-graph/question
Topic:       Graphs (3 / 13) | NeetCode 150 (#111 / 150)
Tags:        Hash Table, Depth-First Search, Breadth-First Search, Graph

Problem Statement:
    Given a node in a connected undirected graph, return a deep copy of the graph.

    Each node in the graph contains an integer value and a list of its neighbors.

    class Node {
        public int val;
        public List<Node> neighbors;
    }

    The graph is shown in the test cases as an adjacency list. An adjacency list is a mapping of nodes to lists, used to represent a finite graph. Each list describes the set of neighbors of a node in the graph.

    For simplicity, nodes values are numbered from 1 to `n`, where `n` is the total number of nodes in the graph. The index of each node within the adjacency list is the same as the node's value (1-indexed).

    The input node will always be the first node in the graph and have `1` as the value.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/ca68c09d-4d0e-4d80-9c20-078c666cf900/public]

    Input: adjList = [[2],[1,3],[2]]

    Output: [[2],[1,3],[2]]

    Explanation: There are 3 nodes in the graph.
    Node 1: val = 1 and neighbors = [2].
    Node 2: val = 2 and neighbors = [1, 3].
    Node 3: val = 3 and neighbors = [2].

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/96c7fb34-26e8-42e0-5f5d-61b8b8c96800/public]

    Input: adjList = [[]]

    Output: [[]]

    Explanation: The graph has one node with no neighbors.

    Example 3:

    Input: adjList = []

    Output: []

    Explanation: The graph is empty.

    Constraints:
    * `0 <= The number of nodes in the graph <= 100`.
    * `1 <= Node.val <= 100`
    * There are no duplicate edges and no self-loops in the graph.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import Optional


# Definition for a Node.

class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        pass


# Local Test Harness
if __name__ == "__main__":
    def _build_graph(adj):
        if not adj:
            return None
        nodes = [Node(i + 1) for i in range(len(adj))]
        for i, nbrs in enumerate(adj):
            nodes[i].neighbors = [nodes[j - 1] for j in nbrs]
        return nodes[0]

    def _graph_to_adj(node):
        if not node:
            return []
        visited = {}
        stack = [node]
        while stack:
            cur = stack.pop()
            if cur.val in visited:
                continue
            visited[cur.val] = [n.val for n in cur.neighbors]
            for n in cur.neighbors:
                if n.val not in visited:
                    stack.append(n)
        return [visited[i] for i in range(1, len(visited) + 1)]

    sol = Solution()
    g1 = _build_graph([[2], [1, 3], [2]])
    c1 = sol.cloneGraph(g1)
    assert c1 is not g1 and _graph_to_adj(c1) == [[2], [1, 3], [2]], "Test 1 Failed"
    g2 = _build_graph([[]])
    c2 = sol.cloneGraph(g2)
    assert c2 is not g2 and _graph_to_adj(c2) == [[]], "Test 2 Failed"
    assert sol.cloneGraph(None) is None, "Test 3 Failed"
    print("✓ All test cases passed!")
