# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        if not head.next.next:
            tail = head.next
            tail.next = head
            head.next = None
            return tail
        

        front, mid, back = head.next.next, head.next, head
        back.next = None

        while front.next:
            mid.next = back
            back = mid
            mid = front
            front = front.next
        mid.next = back
        front.next = mid
        return front
            


        
        