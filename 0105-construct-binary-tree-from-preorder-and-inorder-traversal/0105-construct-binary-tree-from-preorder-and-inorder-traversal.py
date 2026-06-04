# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        def buildTree(left, right): # (0, 4). (2,4) (2,2)
            nonlocal preorder_index
            if left > right: #
                return None
            val = preorder[preorder_index] # 3, 20
            preorder_index += 1
            root = TreeNode(val) # 3, 9, 20

            root.left = buildTree(left, inorder_indexdict[val]-1) # 
            root.right = buildTree(inorder_indexdict[val]+1, right) # 
            return root
            

        
        preorder_index = 0
        inorder_indexdict = {}
        for i, num in enumerate(inorder):
            inorder_indexdict[num] = i

        return buildTree(0,len(preorder)-1)







        # def array_tree(left,right): # 0,4 0,1
        #     nonlocal preorder_index # 
        #     if left>right: # 0>4 0>1
        #         return None
        #     root_val=preorder[preorder_index] # 3 9
        #     root=TreeNode(root_val) #  
        #     preorder_index+=1 # 2
        #     inorder_pos=inorder_index[root_val] # 0
        #     root.left=array_tree(left,inorder_pos-1) # 0,-1
        #     root.right=array_tree(inorder_pos+1,right) # 1,0
        #     return root
            
        
        
        # preorder_index=0
        # inorder_index={} # [9-0, 3-1,15-2, 20-3, 7-4]
        # for i in range(len(inorder)): # 
        #     inorder_index[inorder[i]]=i
        # return array_tree(0,len(inorder)-1) # 0,4