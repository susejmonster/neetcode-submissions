import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        hp = []
        for num, count in freq.items():
            heapq.heappush(hp, (count, num))   # Sort by `count` (first element)
            if len(hp) > k:
                heapq.heappop(hp)              # Drop the lowest frequency

        return [num for count, num in hp]