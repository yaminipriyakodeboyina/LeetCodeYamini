# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        '''
        floys alogritm
        slow and fast pointer

        '''
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast= fast.next.next
            if fast == slow:
                return True
        return False

        # '''
        # floyd's algorithm

        # slow and fast pointer

        # slow = head
        # fast = head.next

        # while slow and fast:
        #     if slow == fast:
        #         return True
        #     slow = slow.next
        #     if  fast.next:
        #         fast = fast.next.next
        #     else:
        #         return false

        # return false

        # '''

        # if not head:
        #     return False
        # slow = head # 3
        # fast = head.next # 2

        # while slow and fast and fast.next: # 3, 2, 0
        #     if slow == fast: # 0==0
        #         return True
        #     slow = slow.next # 0
        #     fast = fast.next.next # 0
        # return False #

       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # # p= head
        # # if  head==None or head.next==None :
        # #     return False
        # # q= head.next.next
        # # while q!=None and q.next!=None:
        # #     if q==p:
        # #         return True
        # #     p=p.next
        # #     q=q.next.next
        # # return False
        # if head is None:
        #     return False
        # slow = head
        # fast = head.next
        # while slow != fast:
        #     if fast is None or fast.next is None:
        #         return False
        #     slow = slow.next
        #     fast = fast.next.next
        # return True
                
        
        