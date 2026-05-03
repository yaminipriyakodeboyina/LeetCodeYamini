# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        '''
        123
        234
        357

        3-2-1
        4-3-2
        7-5-3
        '''
        '''
        head = dummy = ListNode()

        carry = 0
        while l1 and l2:
            ans  = l1.val+l2.val + carry
            unit = ans%10
            carry = ans//10
            node = ListNode(unit)
            dummy.next = node
            dummy = dummy.next
            l1 = l1.next
            l2 = l2.next
        while l1:
            ans = l1.val+carry
            unit = ans%10
            carry = ans//10
            node = ListNode(unit)
            dummy.next = node
            dummy = dummy.next
            l1 = l1.next

         while l2:
            ans = l2.val+carry
            unit = ans%10
            carry = ans//10
            node = ListNode(unit)
            dummy.next = node
            dummy = dummy.next
            l2 = l2.next
        return head
        '''


        head = dummy = ListNode()

        carry = 0
        while l1 and l2:
            ans  = l1.val+l2.val + carry
            unit = ans%10
            carry = ans//10
            node = ListNode(unit)
            dummy.next = node
            dummy = dummy.next
            l1 = l1.next
            l2 = l2.next
        while l1:
            ans = l1.val+carry
            unit = ans%10
            carry = ans//10
            node = ListNode(unit)
            dummy.next = node
            dummy = dummy.next
            l1 = l1.next

        while l2:
            ans = l2.val+carry
            unit = ans%10
            carry = ans//10
            node = ListNode(unit)
            dummy.next = node
            dummy = dummy.next
            l2 = l2.next

        if carry != 0:
            node = ListNode(carry)
            dummy.next = node
            dummy = dummy.next

        return head.next



        
        # if not l1:
        #     return l2
        # if not l2:
        #     return l1
        # if not l1 and not l2:
        #     return l1
        # carry = 0
        # result = ListNode(0)
        # head = result

        # while l1 or l2:
        #     s = carry
        #     if l1:
        #         s += l1.val
        #         l1 = l1.next
        #     if l2:
        #         s += l2.val
        #         l2 = l2.next
        #     carry = s // 10
        #     head.next = ListNode(s%10)
        #     head = head.next  
            
        # if carry != 0:
        #     head.next = ListNode(carry)
        # return result.next


