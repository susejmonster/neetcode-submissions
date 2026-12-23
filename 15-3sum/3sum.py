class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        #-4,-1,-1,0,1,2
        #    l  m   r  
        #       0>sum->move r;0<sum->move l

        ##using three pointer
        ##outer loop + inner while loop
        nums.sort()
        ans = []
        for i in range(len(nums)-2):
            ##skip
            if i>0 and nums[i] == nums[i-1]:
                continue
            
            #init l and r(based on order i<l<r,otherwise infinite loop)
            l,r = i+1,len(nums)-1 
            while l<r:
                curr_sm = nums[r]+nums[l]+nums[i]
                if curr_sm<0:
                    l+=1
                elif curr_sm>0:
                    r-=1
                else:
                    ans.append([nums[l], nums[i] , nums[r]])
                    l+=1 
                    r-=1
                    #Skip duplicate values (inner pointers)
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
        return ans
                    


