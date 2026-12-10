# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        naive solution: use a hashmap (O(n) extra space)
        keep track of all nodes that we have passed already
        check if the current node is already present in the hashmap
        if it is, it is cyclic. if not, add it to the hashmap


        improved solution: O(1) extra space
        two pointers
 
        """

        # visitedNodes = {}

        # while head:
        #     if head in visitedNodes.keys():
        #         return True
        #     else:
        #         visitedNodes[head] = 1
        #         head = head.next
        # return False
        l = r = head
        while r and r.next:
            l = l.next
            r = r.next.next
            if l == r:
                return True
        return False