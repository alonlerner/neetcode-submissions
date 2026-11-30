from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = [[] for _ in range(len(nums) + 1)]
        counter = Counter(nums)

        for num in counter:
            counts[counter[num]].append(num)
        
        res = []
        for i in range(len(counts) - 1, -1, -1):
            while counts[i]:
                res.append(counts[i].pop())
                k -= 1
                if k == 0:
                    return res
