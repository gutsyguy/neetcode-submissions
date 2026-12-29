class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 0:
            return 0

        if len(stones) == 1:
            return stones[0]
        heap = []

        for stone in stones:
            heapq.heappush(heap, -stone)

        while heap:
            if len(heap) == 0:
                return 0

            if len(heap) == 1:
                return -heap[0]
            stone1 = heapq.heappop(heap)
            stone2 = heapq.heappop(heap)

            if stone1 - stone2 != 0:
                stone = abs(stone1) - abs(stone2)
                heapq.heappush(heap, -stone)

        if len(heap) == 0:
                return 0

        if len(heap) == 1:
            return -heap[0]
        

            
        

