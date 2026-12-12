# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        [0, 1, 2, 3, 4, 5]
        0->5->1->4->2->3
        [0, 1, 2] + [5,4,3]
        [0,1,2,3,4]
        [0,1] [4,3,2]
        0->4->1->3->2

        how to split into 2:

        counter variable and we increment by 1 every iteration and we go through the LL
        we can divide counter by 2, and that position is halfway
        linkedlist lookup is O(n), arr is O(1)
        we can convert to array

        two pointer approach with slow and faster pointer

        [0,1,2,5,4,3]
        
        """

        p1 = p2 = head

        while p2 and p2.next:
            p1 = p1.next
            if p2.next:
                p2 = p2.next
            if p2.next:
                p2 = p2.next
        
        prev = None
        while p1:
            dummy = p1.next
            p1.next = prev
            prev = p1
            p1 = dummy
        p1 = prev
        while head != p1 and head.next and p1.next:
            dummyHead = head.next
            dummyP1 = p1.next
            head.next = p1
            p1.next = dummyHead
            p1 = dummyP1
            head=head.next.next
        return


            