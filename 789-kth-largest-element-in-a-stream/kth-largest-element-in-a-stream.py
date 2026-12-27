class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        #make a node
        self.k = k
        self.hp = nums
        heapq.heapify(self.hp)

        while len(self.hp) > self.k:
            heapq.heappop(self.hp)

    def add(self, val: int) -> int:
        ##make a heap when kth larget is called
        
        heapq.heappush(self.hp, val)
        if len(self.hp) > self.k:
            heapq.heappop(self.hp)
        ##when add, add it and call heapify up
        ##return whatever is at k after heapify
        return self.hp[0]
# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)