from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        counts = [[] for _ in range(max(counter.values()) + 1)]

        for num in counter:
            counts[counter[num]].append(num)
        
        res = []
        for i in range(len(counts) - 1, -1, -1):
            while counts[i]:
                res.append(counts[i].pop())
                k -= 1
                if k == 0:
                    return res
