"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        # 21

        # '''
        # iterate through the lisked list
        # and create a new node as we go
        # next -> new node
        # new node randow pointer ->  old node
        # for the next ieteration on the new node
        # we can populate random with new nodes
        # 2 iteration O(2n)
        # '''

        # currNode = head # 7
        # dummy = result = Node(0) # 0
        # while currNode:
        #     newNode = Node(currNode.val, None, currNode) # 7
        #     result.next = newNode # 0-> 7
        #     result = newNode # 7
        #     temp = currNode.next # 13
        #     currNode.next = newNode # 7-> 7
        #     currNode = temp

        # result = dummy.next

        # while result:
        #     if result.random.random:
        #         result.random = result.random.random.next
        #     else:
        #         result.random = None
        #     result = result.next
        # return dummy.next

        '''
        iterate over the nodes
            create new node and assign next pointer to new node next
            point the next pointer to the new node
        
        iterate over the the node again
        point the random pointer of new node to the new node randome pointer
        assign new node next node to next new node
        assing old node next

        '''

        if not head:
            return None

        current = head

        while current:

            copied = Node(current.val, current.next)
            current.next = copied
            current = copied.next


        current = head

        while current:

            if current.random:
                current.next.random = current.random.next
            current = current.next.next

        current = head
        result = current.next

        while current:
            original_next = current.next.next
            if original_next:
                current.next.next = original_next.next
            current.next = original_next
            current = current.next


        return result

