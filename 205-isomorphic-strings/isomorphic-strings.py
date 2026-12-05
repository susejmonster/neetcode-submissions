class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        #e g g -> a d d 
        #e changes to a  , g changes to d
        #we put the tble back together


        ##we need to use hashtable
        mp = [0]*200
        mp2  = [0]*200
        length = len(s)
        
        if length != len(t):
            return False

        for i in range(length):
            if mp[ord(s[i])] != mp2[ord(t[i])]:###to place the letter at its ASCII place
                return False
            mp[ord(s[i])] = i+1 ##frequency ibncreases from 0
            mp2[ord(t[i])] = i+1
        return True
        