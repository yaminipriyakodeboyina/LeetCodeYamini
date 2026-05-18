# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        # def merge2List(lists):
        

        def merge(list1, list2):
            result = dummyNode = ListNode(0)
            while list1 != None and list2 != None:
                if list1.val < list2.val:
                    result.next = list1 
                    list1 = list1.next
                else:
                    result.next = list2
                    list2 = list2.next
                result = result.next
            if list1:
                result.next = list1

            if list2:
                result.next = list2

            return dummyNode.next

        
        interval = 1
        amount = len(lists)
        while interval < amount:
            for i in range(0, amount-interval, 2*interval):
                lists[i] = merge(lists[i], lists[i+interval])
            interval *= 2
        return lists[0] if amount > 0 else None
        



                
        