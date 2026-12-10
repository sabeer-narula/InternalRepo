# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        0->1->2->3
        head, set the head.next's next to itself
        and propogate down the chain
        time complexity: (O(n))
        space: O(1)
        """
        if not head:
            return
        prev, curr, dummy = None, head, None

        while head:
            dummy = head.next
            head.next = prev
            prev = head
            head = dummy
        return prev
