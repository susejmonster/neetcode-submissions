class Solution:
    def combinationSum(self, nums: list[int], target: int) -> list[list[int]]:
        #until target is reached 7
            ##2 3 6 7
            ##2+3+6-> 2+3+7 -> move to 3 and combine with all values
            ##return res
            ##if target is reached(==) append to res

        
        res = []
       
        def back(start, path):
            if sum(path)==target:
                res.append(path[:])
                return 
            
            for i in range(start,len(nums)):
                if sum(path)+nums[i]>target:
                    continue
                            
                
                
                path.append(nums[i])
                back(i, path)
                path.pop()
        back(0,[])
        return res

            
        