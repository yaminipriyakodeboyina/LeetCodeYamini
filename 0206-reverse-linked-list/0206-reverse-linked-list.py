# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        '''
        prev = None 

        head to linked

        iterate over the nodes through while loop
            tmp = head.next
            head.next = prev
            prev = head
            head = tmp

        return prev

        '''

        prev = None

        while head != None:
            tmp = head.next
            head.next = prev
            prev = head
            head = tmp
        return prev


        '''

        1 - > 2
        1 <- 2
        prev = None

        prev    head    tmp 
        None    1       2
        1       2
        2       None         None
                        
        '''



        # '''
        # result = null
        # while head != null:
        #     temp = head.next
        #     head.next = result
        #     result = head
        #     head= temp

        # return result
        # '''

        # result = None #. None
        # while head != None: # 4,5]
        #     temp = head.next # None
        #     head.next = result # 5->4->3->2 ->1-> None
        #     result = head # 5->4->3->2-> 1->None
        #     head = temp # None
        # return result










        # # #  1-> 2->3
        # # # N < - 1
        # # # 1 <-2<-3
        # # if not head:
        # #     return head
        # # prev= None
        # # while head:
        # #     temp = head.next
        # #     head.next = prev
        # #     prev = head
        # #     head = temp
        # # return prev


            
        