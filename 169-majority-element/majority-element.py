class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = {}

        for i in range(0,len(nums)):
            freq[nums[i]] = freq.get(nums[i],0)+1

        for key,cnt in freq.items():
            if cnt>len(nums)//2:
                return key
        
        return 0