class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        
        #[1,2,3]
        # 1 , 12 , 123
        # 2 , 23 , 
        # 3 , []

        #for i for j with some results removed, not exactly i,j=i+1 results->linear with pruning
        #use backtracking to optimize
        res = []
        path =  []
        def back(i,path):
            res.append(path[:])
                
            for j in range(i,len(nums)):
                #i can pick numbers from nums to fill subset but we cannot pick duplicates
                #prune
                if j>i and nums[j]==nums[j-1]:
                    continue
                #add
                path.append(nums[j])
                #explore
                back(j+1,path)
                #remove
                path.pop()
        
        back(0,[])
        return res
            
