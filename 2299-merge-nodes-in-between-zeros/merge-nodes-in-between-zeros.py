class Solution:
    def mergeNodes(self, head: ListNode | None) -> ListNode | None:
        # Output list (dummy stays anchored at front, tail moves)
        dummy = ListNode(0)
        tail = dummy

        # Input reader: skip the initial 0
        r = head.next

        while r:
            sm = 0
            while r.val != 0:
                sm += r.val
                r = r.next

            # Append the merged sum node to the output list
            tail.next = ListNode(sm)
            tail = tail.next

            # Move r past the 0 to start the next chunk (or None at the end)
            r = r.next

        return dummy.next