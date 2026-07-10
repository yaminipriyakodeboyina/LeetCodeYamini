# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        '''
        3
        c 2

        1,2,3,4,5
          p2
        '''
        
        dummy = ListNode(0)

        dummy.next= head
        lead = follow = dummy
        count = 0
        while lead != None:

            lead = lead.next
            count+=1

            if count > n+1:
                follow = follow.next
        if follow.next:
            follow.next=follow.next.next
        return dummy.next



        # '''
        # lead = follow = head
        # count =1
        # while lead:
        #     lead = lead.next
        #     count+=1
        #     if count > n+1:
        #         follow = follow.next
        # return follow
        # '''

        # dummy = ListNode()
        # dummy.next=head
        
        # lead = follow = dummy

        # count = 0

        # while lead:
        #     lead = lead.next
        #     count+=1
        #     if count > n+1:
        #         follow = follow.next
        # if follow.next:
        #     follow.next = follow.next.next
        # return dummy.next




        
        # # # TC O(n) SCO(1)
        # # # two pointers, 

        # # # 1.while curr.next is None
        # # # 3. counter pointert increments an have count  increament
        # # # 4. when count is n 2nd pointer starts from head or 2nd ponter increment 
        # # if head is None or (head.next is None and n == 1):
        # #     return None
        
        # # count = 0 #0
        # # dummy = ListNode(None,head) # p -1-2
        # # resultPointer = dummy
        # # curr = resultPointer #curr= p
        # # while curr.next: #true
        # #     curr = curr.next #2
        # #     count +=1 # 2
        # #     if count >= n+1: # 2>=3 true
        # #         resultPointer = resultPointer.next # p

        # # resultPointer.next = resultPointer.next.next   #1-2-3-5
        # # return dummy.next
        


















        # # # dummy = ListNode(0)
        # # # dummy.next = head

        # # # first = dummy p-1-2
        # # # second = dummy. p-1-2
        # # # for i in range(n+1):  2
        # # #     first = first.next None
        # # # while first is not None:
        # # #     first = first.next
        # # #     second = second.next
        # # # second.next = second.next.next
        # # # return dummy.next