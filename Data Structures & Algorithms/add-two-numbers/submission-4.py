# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry, res = 0, ListNode(None, None)
        temp = res

        while l1 or l2 or carry:
            temp.next = ListNode(None, None)
            temp = temp.next
            total = carry 
            total += l1.val if l1 else 0
            total += l2.val if l2 else 0
            carry = total // 10
            temp.val = total % 10
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next


        
        return res.next





        
