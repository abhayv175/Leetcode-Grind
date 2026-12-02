"""
Problem:     042. LRU Cache
Difficulty:  Medium
Link:        https://neetcode.io/problems/lru-cache/question
Topic:       Linked List (9 / 11) | NeetCode 150 (#42 / 150)
Tags:        Hash Table, Linked List, Design, Doubly-Linked List

Problem Statement:
    Implement the [Least Recently Used (LRU)](https://en.wikipedia.org/wiki/Cache_replacement_policies#LRU) cache class `LRUCache`. The class should support the following operations

    * `LRUCache(int capacity)` Initialize the LRU cache of size `capacity`.
    * `int get(int key)` Return the value corresponding to the `key` if the `key` exists, otherwise return `-1`.
    * `void put(int key, int value)` Update the `value` of the `key` if the `key` exists. Otherwise, add the `key`-`value` pair to the cache. If the introduction of the new pair causes the cache to exceed its capacity, remove the least recently used key.

    A key is considered used if a `get` or a `put` operation is called on it.

    Ensure that `get` and `put` each run in O(1) average time complexity.

    Example 1:

    Input:
    ["LRUCache", [2], "put", [1, 10],  "get", [1], "put", [2, 20], "put", [3, 30], "get", [2], "get", [1]]

    Output:
    [null, null, 10, null, null, 20, -1]

    Explanation:
    LRUCache lRUCache = new LRUCache(2);
    lRUCache.put(1, 10);  // cache: {1=10}
    lRUCache.get(1);      // return 10
    lRUCache.put(2, 20);  // cache: {1=10, 2=20}
    lRUCache.put(3, 30);  // cache: {2=20, 3=30}, key=1 was evicted
    lRUCache.get(2);      // returns 20
    lRUCache.get(1);      // return -1 (not found)

    Constraints:
    * `1 <= capacity <= 3000`
    * `0 <= key <= 10^4`
    * `0 <= value <= 10^5`
    * At most `2 * 10^5` calls will be made to `get` and `put`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class LRUCache:

    def __init__(self, capacity: int):
        pass
        

    def get(self, key: int) -> int:
        pass
        

    def put(self, key: int, value: int) -> None:
        pass


# Local Test Harness
if __name__ == "__main__":
    lru = LRUCache(2)
    lru.put(1, 10)
    assert lru.get(1) == 10, "Test 1 Failed"
    lru.put(2, 20)
    lru.put(3, 30)
    assert lru.get(2) == 20, "Test 2 Failed"
    assert lru.get(1) == -1, "Test 3 Failed"
    print("✓ All test cases passed!")
