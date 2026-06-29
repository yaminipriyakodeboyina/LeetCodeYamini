# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        '''
        prefixsum

        preorder traversal

        at root, calculate prefixsum
        check if prefixsum in dict, count += dict[prefixsum]
        dict[targetsum-prefixsum]+=1
        postorder(root.left) postordre(root.right)
        remove the dict[targetsum-prefixsum]-=1

        '''
        '''
            6
        3       2
    1       0   -4   2
-6  
targetsum 4. ans 3.  // 4-6 = -2

    prefix          prefixDict          count
     10               0->1                2
                       6->1
                       9->1
                       8->1
                       10->1
                       
        '''
# a - b = target
# b-a = target
        def postorder(root, prefix):
            nonlocal count, prefix_count
            if not root:
                return

            prefix += root.val

            if prefix-targetSum in prefix_count:
                count += prefix_count[prefix-targetSum]
            
            prefix_count[prefix] += 1

            postorder(root.left, prefix)
            postorder(root.right, prefix)

            # prefix -= root.val
            prefix_count[prefix] -= 1

        
        count = 0
        prefix_count = defaultdict(int)
        prefix_count[0] = 1
        postorder(root, 0)
        return count

            
        
        