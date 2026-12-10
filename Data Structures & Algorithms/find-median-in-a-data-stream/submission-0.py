class MedianFinder:

    def __init__(self):
        self.minheap = []
        self.maxheap = []
        self.even = True

    def addNum(self, num: int) -> None:
        if self.even:
            heapq.heappush(self.minheap, num)
            heapq.heappush(self.maxheap, -heapq.heappop(self.minheap))
        else:
            heapq.heappush(self.maxheap, -num)
            heapq.heappush(self.minheap, -heapq.heappop(self.maxheap))
        
        self.even = not self.even

    def findMedian(self) -> float:
        
        if self.even:
            return (-self.maxheap[0] + self.minheap[0]) / 2.0
        else:
            return -self.maxheap[0]