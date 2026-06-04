# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


'''
tree - >string


        1
    2          3
4       5  6      7
if not root
    add null

add root
preOrder(root.left)
preorder(root.right)
1, 2, 4, None, None, 5, None , None 3, 6, None,None, 7, None, None

    1
2   

add node 
node.left = preOrder(i+1)
node.right = preorder(i+1)

return root
'''

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """

        # dfs
        def dfs(root):
            if not root:
                result.append("None")
                return
            result.append(str(root.val))
            dfs(root.left)
            dfs(root.right)

        result = []
        dfs(root)
        print(result)
        return ",".join(result)


        

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        def dfs(queue):
            val = queue.popleft()
            if val == "None":
                return None
            node = TreeNode(val)
            node.left = dfs(queue)
            node.right = dfs(queue)
            return node
            

        queue = deque(data.split(","))
        return dfs(queue)
        

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))