class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        #[1   ,2,  3,4]    ;  pref = 1*1
        #      l                    suff = 1*3*4
        #      l     r    ans = [24 , 12 , 2 , 6]
        #linear scan as prefix arr:
        #in1-> nums i , pref, ans-> go till nums[i] mult each value till there->out ans array
        ans = []
        pref = [1]*len(nums)
        for i in range(1,len(nums)):
            pref[i] = pref[i-1]*nums[i-1]
        
        #in2->nums i , suff, ans-> from end of array, mult each value till nums[i]->out by multiplying each ans arr val
        suff = [1]*len(nums)
        for j in range(len(nums)-2,-1,-1):
            suff[j] = suff[j+1]*nums[j+1]
         
        ans = [pref[i] * suff[i] for i in range(len(nums))]    
        return ans
        
