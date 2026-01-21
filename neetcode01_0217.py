from typing import Optional
from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        nonDup = {}
        for i in range(len(nums)):
            if nonDup.get(nums[i]) == 1 :
                return True
            nonDup[nums[i]] = 1
        return False
    
s = Solution()

print(
    s.containsDuplicate([1,2,3,1]),
    "=?=",
    True,
)