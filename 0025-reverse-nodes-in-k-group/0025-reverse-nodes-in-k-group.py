# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        '''
        currNode = head
        dummynode.next =head
        prev = DummyNode
        while currNode:
            node  = currNode
            count = 1
            while count < k and node:
                node = node.next
                count +=1

            if node:
                reverse(currNode)
            prev.next = node
            prev = currNode
            currNode = curr.node.next
            
            if count < k and node == None:
                return head

        '''
        def reverse(startNode, endNode):
            prev = None

            currNode = startNode

            while currNode != endNode:
                nextNode = currNode.next
                currNode.next = prev
                prev = currNode
                currNode = nextNode
            currNode.next = prev
            return currNode, startNode


        dummyNode = ListNode()
        dummyNode.next = head
        
        startNode = head
        prevNode = dummyNode

        while startNode:
            endNode = startNode
            count =1
            while count < k and endNode:
                count+=1
                endNode = endNode.next

            if endNode:
                temp = endNode.next
                reversedStartNode, reversedEndNode = reverse(startNode, endNode)
                prevNode.next = reversedStartNode
                reversedEndNode.next = temp
                prevNode = reversedEndNode
                startNode = temp
            else:
                return dummyNode.next

        return dummyNode.next



        