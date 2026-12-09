class Solution:
    def check(self,l,r,arr):
        while l <= r:
            if arr[l]!=arr[r]:
                return False
            l+=1
            r-=1

        return True
         
    def validPalindrome(self, s: str) -> bool:
        
        #abca
        #l  r
        left = 0
        right = len(s)-1
        while left<=right:
            if s[left]!=s[right]:
                return self.check(left+1,right,s) or self.check(left,right-1,s)
            left+=1
            right-=1 
        return True
       
