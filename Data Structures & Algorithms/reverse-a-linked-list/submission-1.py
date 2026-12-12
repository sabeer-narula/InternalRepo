# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        0<-1->2->3->4->5
        iterate through LL from L to R
        swapping the direction of the next pointer as we iterate
        using a dummy holder to hold the value of the node that is being seperated during the reversal
        """
        if not head:
            return
        dummy = prev = None

        while head:
            dummy = head.next
            head.next = prev
            prev = head
            head = dummy
            
        return prev
