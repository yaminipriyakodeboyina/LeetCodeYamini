"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':


        '''
            a
        b       c
    d      e   f   g

        get the deplth

        for p 
        q

        shorthen the depth for longer depth

        loop and check p == q


        '''



        def get_depth(root):
            
            depth = 0
            while root.parent is not None:
                root = root.parent
                depth += 1
            return depth


        p_len = get_depth(p)
        q_len = get_depth(q)

        while p_len < q_len:
            q= q.parent
            q_len -= 1

        while q_len < p_len:
            p = p.parent
            p_len -= 1

        while p != q:
            p = p.parent
            q = q.parent
        return p


        