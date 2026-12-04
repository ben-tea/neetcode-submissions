# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        single = head
        double = head

        while double != None and single != None:
            single = single.next
            double = double.next
            if double == None:
                return False
            double = double.next

            if double == single:
                return True
        return False