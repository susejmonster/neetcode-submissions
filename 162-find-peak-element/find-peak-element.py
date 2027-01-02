class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        #1,2,3,1
        #from each element 
            #go to its neighbors
            #if neighbor is bigger, end and go to next index
            #if neighbor is smaller, check other neighbir
                #return that number else go ahead
        

        def trav(i):
            if i == 0 or i == len(nums)-1:
                if i+1<=len(nums)-1:
                    if nums[i]>nums[i+1]:
                        return i
                elif i-1>=0:
                    if nums[i-1]<nums[i]:
                        return i
            else:
                left = nums[i-1]
                right = nums[i+1]
                if left < nums[i] and right < nums[i]:
                    return i
            return False
                    
        if len(nums)<=1:
            return 0
        for i in range(0,len(nums)):
            ##in i->out peak element
            ##0 evaluates to false on python so use this line instead or just dont mix function types
            res = trav(i)
            if res is not False:
                return res


