from typing import Optional
from typing import List

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sLetters = {}
        tLetters = {}
        for char in s:
            if sLetters.get(char) is None:
                sLetters[char] = 1
            sLetters[char] += 1

        for char in t:
            if tLetters.get(char) is None:
                tLetters[char] = 1
            tLetters[char] += 1

        if sLetters == tLetters:
            return True

        return False
    
s = Solution()

print(
    s.isAnagram("anagram", "nagaram"),
    "=?=",
    True,
)