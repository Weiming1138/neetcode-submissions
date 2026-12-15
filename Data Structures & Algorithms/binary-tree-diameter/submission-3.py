# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0 #initialize result using self because we use res in helper function 

        def dfs(root):
            if not root: #if there is no left or right root, then return 0
                return 0
            
            left = dfs(root.left) #recursively run left and right of root to get their length values
            right = dfs(root.right)
            self.res = max(self.res, left + right) #and update that value into result

            return max(left,right) + 1 #add one because of root node and find the max length when going from left and right direction
        
    
        dfs(root) #call dfs function for root
        return self.res #return that result
        

        