import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        hp = []
        for num, count in freq.items():
            heapq.heappush(hp, (count, num))   
            if len(hp) > k:
                heapq.heappop(hp)              

        return [num for count, num in hp]