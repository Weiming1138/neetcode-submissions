# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None: #Base case. If there is no root, then height will be balanced
            return True
        
        left = self.height(root.left) #variables for left and right side of root using helper function to determine numerical value of the left/right
        right = self.height(root.right)

        if abs(left - right) > 1: #check to see if their difference is less than or equal to 1, if it isn't then that means either the left or right is longer and return false
            return False
        
        #recursively run function again to check the left and right of new root nodes
        return self.isBalanced(root.left) and self.isBalanced(root.right)
        
    def height(self, root: Optional[TreeNode]) -> int: #Helper function because original function only returns boolean, we need a function find the length integer
        if root is None: #base case
            return 0
        
        #Basically just gives the total height of either left or right side
        return 1 + max(self.height(root.left), self.height(root.right))
        
        

        