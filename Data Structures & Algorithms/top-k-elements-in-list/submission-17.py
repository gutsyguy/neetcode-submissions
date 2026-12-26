class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}

        for num in nums:
            counter[num] = 1 + counter.get(num, 0)

        heap = []

        for val, freq in counter.items():
            heapq.heappush(heap, (-freq, val))

        res = []

        while k > 0:
            freq, val = heapq.heappop(heap)
            res.append(val)
            k -= 1

        return res