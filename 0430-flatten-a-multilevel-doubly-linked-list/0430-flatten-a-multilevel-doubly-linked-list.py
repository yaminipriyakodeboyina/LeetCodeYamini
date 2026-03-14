"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        # recurion
            # return flatten
        # call recursive every node you encountered
        # and add the rest
        if not head:
            return None
        prev =  Node(None,None, head, None)
        head.prev = prev
        self.flattenDfs(prev, head)
        prev.next.prev = None
        return prev.next

    def flattenDfs(self,last_node, curr_node):

        if curr_node is None:
            return last_node
       
        curr_node.prev = last_node
        last_node.next= curr_node
        
        temp_node = curr_node.next
        
        tail = self.flattenDfs(curr_node, curr_node.child)
        curr_node.child = None
        return self.flattenDfs(tail, temp_node)

        


    
            
            


        