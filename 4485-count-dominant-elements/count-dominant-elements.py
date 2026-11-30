class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        
        if len(nums)==1:#no neigh
            return 1
        
        #[1,10,2]
        def trav(i,cnt):
            if i >= len(nums):
                return cnt
            print(i)
            avg = 0 
            if i-1<0:##left border
                avg = nums[i+1]
                
            elif i+1>=len(nums):##right border
                avg = nums[i-1] 
               
            else:
                avg = nums[i-1]+nums[i+1]
                avg = avg/2

            if avg<=nums[i]:
                cnt+=1
            return trav(i+1,cnt)###int is immuatable
            
        
        return trav(0,0)