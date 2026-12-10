# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        """
        list1: 1->6->7->9
        list2: 2->3->4->8
        take the lower of the two starting numbers. thats the list we are returning
        we then compare the nexts of each list and set that as the next our the list we are returning, while using a dummy variable to capture the remainder of the linkedlist
        """
        # head = None
        # if list1 and list2:
        #     if list1.val <= list2.val:
        #         head = list1
        #         tail = head
        #         list1 = list1.next
        #     else:
        #         head = list2
        #         tail = head
        #         list2 = list2.next
        # elif list1:
        #     return list1
        # elif list2:
        #     return list2
        # else:
        #     return
        dummy = ListNode()
        tail = dummy
        
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 or list2
        
        
        return dummy.next
        