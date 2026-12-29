class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-s for s in stones]
        heapq.heapify(heap)

        while heap:
            if len(heap) == 0:
                return 0

            if len(heap) == 1:
                return -heap[0]
            stone1 = heapq.heappop(heap)
            stone2 = heapq.heappop(heap)

            
            stone = abs(stone1) - abs(stone2)
            heapq.heappush(heap, -stone)

        return abs(stones[0])
        

            
        

