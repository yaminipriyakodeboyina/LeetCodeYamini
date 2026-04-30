# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:


        '''
        1-2-3-4-5

        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
        '''

        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
        


    #     # loop till if there is curr.next and curr
    #     # fast pointer and slow pointer
    #     # fast .next.next, slow next
    #     # slow middle if odd, if evemn in 2nd middle

    #     if head is None or head.next is None: # [1,2,3,4,5]
    #         return head

    #     slow = fast = head # 1-2-3-4-5
    #     while fast and fast.next: # False
    #         slow = slow.next # 4-5-6
    #         fast = fast.next.next #None
    #     return slow # 4-5-6
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
    # #     p1, p2= head, head

    # #     while p2 != None and p2.next != None:
    # #         p1 = p1.next
    # #         p2 = p2.next.next
    # #     return p1

        
        


















        