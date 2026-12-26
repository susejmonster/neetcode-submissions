# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #var is linked list node
        #if no ll, return none
        #1: move to curr node,store prev node as well
        #2: at curr node, curr.next = prev , prev  moves to new list
        #    1 2 3->   4 5-> PREV.NEXT = NONE 
        #    ^   ^
        #    l   r
        #     l 
            #store r.next as h2
            #r.next  = l 3->2->1->#
            #l  = r
            #r = h2

        l = None
        r = head
        while r:
            new = r.next
            r.next = l
            l = r
            r = new
        return l

