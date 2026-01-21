from typing import Optional
from typing import List
from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        parenthesisChars = {'(': ')', '[': ']', '{': '}'}

        for char in s:
            if (char in list(parenthesisChars.keys())):
                stack.append(char)
            else:
                if (len(stack) == 0):
                    return False
                popped_element = stack.pop()
                if parenthesisChars[popped_element] != char:
                    return False

        if (len(stack) != 0):
            return False
        return True

    
s = Solution()

print(
    s.isValid("()"),
    "=?=",
    True,
)
print(
    s.isValid("()[]{}"),
    "=?=",
    True,
)
print(
    s.isValid("(]"),
    "=?=",
    False,
)
