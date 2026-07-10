# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
            
        result = p3 = ListNode(0,None)

        p1 = list1 
        p2 = list2

        while p1!=None and p2!=None:
            if p1.val < p2.val:
                result.next = p1
                p1=p1.next
                result = result.next
            else:
                result.next=p2
                p2=p2.next
                result=result.next
        if p1:
            result.next = p1
        if p2:
            result.next=p2
        return p3.next