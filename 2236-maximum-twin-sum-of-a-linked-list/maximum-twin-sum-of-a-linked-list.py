# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        ##traverse all i
            ##at each i find the n-1-i node**
            ##sum the two
            ##compare to max(runningsum,totalsum)

        ##use converging two pointer to put into hasmap
        ##find sums from hashmap

        c,idx = head,0
        mp = {}
       #5 4 2 1
       #c = c.next
        while c:
            mp[idx] = c
            idx+=1
            c = c.next
        
        l,r = 0,len(mp)-1
        mx = 0
        while l<=r:
            sm = mp[l].val+mp[r].val
            mx = max(sm,mx)
            l+=1
            r-=1
        return mx
        