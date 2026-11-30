class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        res = []
        l = 0

        while l < len(nums):
            r = l
            # Look one step ahead: keep stretching r while the next number is +1
            while r + 1 < len(nums) and nums[r + 1] == nums[r] + 1:
                r += 1

            # Format the completed range [l..r]
            if l == r:
                res.append(str(nums[l]))
            else:
                res.append(f"{nums[l]}->{nums[r]}")

            # Jump l to the start of the next range
            l = r + 1

        return res
        ##two p0inter types:
        ##converging,diverging,
        ##chunking
        ##sliding window
        ##read-write
        ##fastslow