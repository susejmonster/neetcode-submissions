class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        res = []
        path = []
        nums.sort()
        def back(i,path):
            
            res.append(path[:])
          
           
            ##in the nums arr, select all other numbers , do not select duplicates,
            for j in range(i, len(nums)):
                if j>i and nums[j]==nums[j-1]:#skip at recursion depth##imp
                    continue
                
                path.append(nums[j])
                back(j+1, path)
                path.pop()
        back(0,[])
        return res