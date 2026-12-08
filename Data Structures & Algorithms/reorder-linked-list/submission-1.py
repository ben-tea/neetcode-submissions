# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        temp = head
        stack = []
        while temp:
            stack.append(temp)
            temp = temp.next
        length = len(stack)

        left = head
        right = head
        while len(stack) > (length + 1) // 2:
            right = right.next
            left.next = stack.pop()
            left = left.next
            left.next = right
            left = left.next
        
        right.next = None

