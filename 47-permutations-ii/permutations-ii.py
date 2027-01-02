class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        used = [False] * len(nums)

        def back(path):
            if len(path) == len(nums):
                res.append(path[:])
                return

            for j in range(len(nums)):
                if used[j]:
                    continue
                if j > 0 and nums[j] == nums[j - 1] and not used[j - 1]:
                    continue

                used[j] = True
                path.append(nums[j])
                back(path)
                path.pop()
                used[j] = False

        back([])
        return res