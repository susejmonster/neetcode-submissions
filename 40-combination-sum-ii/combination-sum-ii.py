class Solution:
    def combinationSum2(self, nums: list[int], target: int) -> list[list[int]]:
        ##same as combination sum but now sort and skip duplicates in inner loop
        nums.sort()
        res = []

        def back(start,path,curr):
            if curr==target:
                res.append(path[:])
                return

            for i in range(start,len(nums)):
                #if nums[i-1]==nums[i]:
                #    continue
                if i > start and nums[i] == nums[i - 1]:   
                    continue
                if curr+nums[i]>target:
                    break

                path.append(nums[i])
                back(i+1,path,curr+nums[i])
                path.pop()

        back(0,[],0)
        return res