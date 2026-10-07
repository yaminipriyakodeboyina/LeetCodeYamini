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

Serialize
preorder traversal to change string

root, left, right
add val as string and "None" none
result string

deserialization:

string
val = result[index]
index+=1
root.val = int(val)
root.left = preoreder()
root.right = preoder()

'''

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """

        def preorder(root):

            if not root:
                result.append("None")
                return
            
            result.append(str(root.val))
            preorder(root.left)
            preorder(root.right)


        result = []
        preorder(root)
        return ",".join(result)
        
        '''
            10
        3       5
    2      N   N    7 

    result = 10, 3, 2, None, None, None, 5, None, 7, None, None

        index - 2    n = 11
        val - 10

        10
    3       5
2     N   N     7
N N          N       N



        '''

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        def  preorder():
            nonlocal index
            # if index == n:
            #     return None
            val = data[index]
            index +=1
            if val == "None":
                return None
            
            root = TreeNode(int(val))
            root.left = preorder()
            root.right = preorder()
            return root
        data = data.split(",")
        n = len(data)
        index = 0
        return preorder()

        

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))