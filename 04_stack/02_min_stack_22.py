"""
Problem:     022. Min Stack
Difficulty:  Medium
Link:        https://neetcode.io/problems/minimum-stack/question
Topic:       Stack (2 / 6) | NeetCode 150 (#22 / 150)
Tags:        Stack, Design

Problem Statement:
    Design a stack class that supports the `push`, `pop`, `top`, and `getMin` operations.

    * `MinStack()` initializes the stack object.
    * `void push(int val)` pushes the element `val` onto the stack.
    * `void pop()` removes the element on the top of the stack.
    * `int top()` gets the top element of the stack.
    * `int getMin()` retrieves the minimum element in the stack.

    Each function should run in O(1) time.

    Example 1:

    Input: ["MinStack", "push", 1, "push", 2, "push", 0, "getMin", "pop", "top", "getMin"]

    Output: [null,null,null,null,0,null,2,1]

    Explanation:
    MinStack minStack = new MinStack();
    minStack.push(1);
    minStack.push(2);
    minStack.push(0);
    minStack.getMin(); // return 0
    minStack.pop();
    minStack.top();    // return 2
    minStack.getMin(); // return 1

    Constraints:
    * `-2^31 <= val <= 2^31 - 1`.
    * `pop`, `top` and `getMin` will always be called on non-empty stacks.
    * At most 3 * 10^4 calls will be made to `push`, `pop`, `top`, and `getMin`.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations


class MinStack:

    def __init__(self):
        pass
        

    def push(self, val: int) -> None:
        pass
        

    def pop(self) -> None:
        pass
        

    def top(self) -> int:
        pass
        

    def getMin(self) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    min_stack = MinStack()
    min_stack.push(1)
    min_stack.push(2)
    min_stack.push(0)
    assert min_stack.getMin() == 0, "Test 1 Failed"
    min_stack.pop()
    assert min_stack.top() == 2, "Test 2 Failed"
    assert min_stack.getMin() == 1, "Test 3 Failed"
    print("✓ All test cases passed!")
