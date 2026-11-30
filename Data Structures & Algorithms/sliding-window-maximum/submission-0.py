import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        heap = []
        for i in range(k):
            heap.append((-nums[i], i))
        heapq.heapify(heap)
        res.append(-heap[0][0])

        for i in range(k, len(nums)):
            heapq.heappush(heap, (-nums[i], i))
            while i - heap[0][1] >= k:
                heapq.heappop(heap)
            res.append(-heap[0][0])

        return res