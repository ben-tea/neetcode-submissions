# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode()
        pointer = head
        while list1 and list2:
            pointer.next = ListNode()
            pointer = pointer.next
            if list1.val > list2.val:
                pointer.val = list2.val
                list2 = list2.next
            else:
                pointer.val = list1.val
                list1 = list1.next

            
        
        while list1 or list2:
            pointer.next = ListNode()
            pointer = pointer.next
            if list1:
                pointer.val = list1.val
                list1 = list1.next
            else:
                pointer.val = list2.val
                list2 = list2.next
        

        return head.next
        
        
