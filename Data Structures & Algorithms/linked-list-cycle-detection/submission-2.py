# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        single, double = head, head

        while double and double.next:
            single = single.next
            double = double.next.next
            if double == single:
                return True
        return False