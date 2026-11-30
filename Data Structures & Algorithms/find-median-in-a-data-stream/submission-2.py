import heapq
class MedianFinder:

    def __init__(self):
        self.sheap = []
        self.bheap = []

    def addNum(self, num: int) -> None:
        if not self.bheap:
            self.bheap.append(num)
        elif num > self.bheap[0]:
            heapq.heappush(self.bheap, num)
            if len(self.bheap) - len(self.sheap) > 1:
                heapq.heappush(self.sheap, -heapq.heappop(self.bheap))
        elif not self.sheap:
            self.sheap.append(-num)
        elif num < -self.sheap[0]:
            heapq.heappush(self.sheap, -num)
            if len(self.sheap) - len(self.bheap) > 1:
                heapq.heappush(self.bheap, -heapq.heappop(self.sheap))
        else:
            if len(self.bheap) > len(self.sheap):
                heapq.heappush(self.sheap, -num)
            else:
                heapq.heappush(self.bheap, num)

    def findMedian(self) -> float:
        if len(self.sheap) > len(self.bheap):
            return -self.sheap[0]
        elif len(self.bheap) > len(self.sheap):
            return self.bheap[0]
        else:
            return (-self.sheap[0] + self.bheap[0]) / 2
        