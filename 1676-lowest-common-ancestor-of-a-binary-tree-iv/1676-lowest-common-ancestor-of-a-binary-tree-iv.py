# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', nodes: 'List[TreeNode]') -> 'TreeNode':


        def preorder(root):
            # nonlocal count
            if not root:
                return 0, None

            left, left_result = preorder(root.left)
            
            if left_result != None:
                return left, left_result

            right, right_result = preorder(root.right)

            if right_result != None:
                return right, right_result
            
            count = right+left
            if root in nodes_set:
                count += 1
            if count == len(nodes_set):
                return count, root
            return count, None
            


        nodes_set = set(nodes)
        # count = 0
        _, result = preorder(root)
        return result

        # def get_depth(root):
            
        #     depth = 0
        #     while root.parent is not None:
        #         root = root.parent
        #         depth += 1
        #     return depth

        # def find_lca(p,q):
        #     p_len = get_depth(p)
        #     q_len = get_depth(q)

        #     while p_len < q_len:
        #         q= q.parent
        #         q_len -= 1

        #     while q_len < p_len:
        #         p = p.parent
        #         p_len -= 1

        #     while p != q:
        #         p = p.parent
        #         q = q.parent
        #     return p

        # n = len(nodes)

        # node = nodes[0]
        # for i in range(1, n):
        #     next_node = nodes[i]
        #     node = find_lca(node, next_node)

        # return node

        
