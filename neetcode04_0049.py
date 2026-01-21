from typing import Optional
from typing import List


# class Solution:
#         def groupAnagrams(self, strs):
#         anagram_dict = {}
        
#         for word in strs:
#             sorted_word = ''.join(sorted(word))
#             if sorted_word not in anagram_dict:
#                 anagram_dict[sorted_word] = []
#             anagram_dict[sorted_word].append(word)
            
#         return list(anagram_dict.values())

def isAnagram(s: str, t: str) -> bool:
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

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 0:
            return []
        
        grouped_anagrams = [[strs[0]]]
        strs.pop(0)

        for string in strs:
            flag = False
            for i, group in enumerate(grouped_anagrams):
                if (isAnagram(string, group[0])):
                    grouped_anagrams[i].append(string)
                    flag = True
                    break
            if (not flag):
                grouped_anagrams.append([string])
                
        return grouped_anagrams
    
s = Solution()

print(
    s.groupAnagrams(["eat","tea","tan","ate","nat","bat"]),
    "=?=",
    [["bat"],["nat","tan"],["ate","eat","tea"]],
)