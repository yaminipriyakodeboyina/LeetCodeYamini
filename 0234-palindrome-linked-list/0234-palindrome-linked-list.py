# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        # reverse linked list
        # if two O(n) and SC O(n) 

        # slow and fast pointer
        # reverse the slow pointer
        #equal
        def find_first_half(head):
            slow = fast = head
            while fast.next and fast.next.next:
                slow = slow.next
                fast = fast.next.next
            return slow

        def reverse(node):
            prev = None
            while node != None:
                tmp = node.next
                node.next = prev
                prev = node
                node = tmp
            return prev
                
        first_half_end = find_first_half(head)
        second_half_start = reverse(first_half_end.next)
        
        result = True
        while result and second_half_start != None:
            if head.val != second_half_start.val:
                result = False
            second_half_start = second_half_start.next
            head= head.next
        return result
            

        
        

        
        