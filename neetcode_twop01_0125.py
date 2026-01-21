import re
from typing import Optional
from typing import List
from collections import deque


class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = re.sub(r'[^a-zA-Z0-9]', '', s)

        for i in range(len(s)):
            if s[i] != s[len(s)-i-1]:
                return False

        return True

s = Solution()

print(
    s.isPalindrome("A man, a plan, a canal: Panama"),
    "=?=",
    True,
)
print(
    s.isPalindrome("race a car"),
    "=?=",
    False,
)
print(
    s.isPalindrome(" "),
    "=?=",
    True,
)
