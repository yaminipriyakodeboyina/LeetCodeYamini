# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None or head.next == None:
            return head
        prev = head
        current = head.next
        while current:
            if prev.val == current.val:
                prev.next = current.next
                current = current.next
                continue
            prev = current
            current = current.next
        return head
            


                
        