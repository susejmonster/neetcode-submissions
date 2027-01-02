import heapq
class Solution:
    def secondHighest(self, s: str) -> int:
        seen = set()
        for ch in s:
            if ch.isdigit():
                seen.add(int(ch))

        if len(seen) < 2:
            return -1

        hp = []
        for num in seen:
            heapq.heappush(hp, num)
            if len(hp) > 2:
                heapq.heappop(hp)

        return hp[0]   # Root of size-2 min-heap = 2nd largest!