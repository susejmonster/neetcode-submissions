# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #1->2->3->4->5->
        #4->5->    1->2->3->
        #at each i: store prev ;take last of linked list last.next = head,;prev.next = None;i=i.next
        prev = None
        curr = head
        
        while curr:   
            
            tmp = curr.next
            curr.next = prev
            
            prev=curr
            curr=tmp
        return prev




