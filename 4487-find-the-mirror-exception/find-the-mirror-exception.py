class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        if len(nums)<=1 and nums[0]<=1:#single digit 
            return -1
        
        #[19,18,18,91]
        #reverse: 91,81,81
        #search for each rev

        #19  9 1 2 -> 0+9*10^2=90 + 1*10^1 91
        
        for i in nums:
            i = str(i)
            rev = i[::-1]
            rev = int(rev)
            print(rev)
            valid = False
            for j in nums:
                if j==rev:
                    valid = True
                    break
                
            if not valid:
                return int(i)
        return -1
        

        
        