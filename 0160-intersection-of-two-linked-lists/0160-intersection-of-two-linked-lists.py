# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:


        '''
        heada and headb
        iterate through the end of the respective list
        exchange the pointer to the opposite list
        we will stop if heada == headb
        reach null
        return null
        '''
        currNodeA = headA
        currNodeB = headB
        while currNodeA != currNodeB:
            if currNodeA:
                currNodeA = currNodeA.next
            else:
                currNodeA = headB
            if currNodeB:
                currNodeB = currNodeB.next
            else:
                currNodeB = headA
            
        return currNodeA




        # a = headA
        # b = headB

        # while a!=b:
        #     if a == None:
        #         a = headB
        #     else:
        #         a = a.next
            
        #     if b == None:
        #         b = headA
        #     else:
        #         b = b.next
        # return a