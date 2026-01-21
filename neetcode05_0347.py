from typing import Optional
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqNumsDic = {}
        for num in nums:
            if freqNumsDic.get(num) == None:
                freqNumsDic[num] = 1
            else:
                freqNumsDic[num] += 1
        
        freqNumsDic = dict(sorted(freqNumsDic.items(), key=lambda item: item[1], reverse=True))
        freqNumsDic = list(freqNumsDic.keys())
        answer = []

        for i in range(k):
            answer.append(freqNumsDic[i])

        return answer

    
s = Solution()

print(
    s.topKFrequent([1,1,1,2,2,3], 2),
    "=?=",
    [[1,2]],
)

print(
    s.topKFrequent([1,2,1,2,1,2,3,1,3,2], 2),
    "=?=",
    [[1,2]],
)