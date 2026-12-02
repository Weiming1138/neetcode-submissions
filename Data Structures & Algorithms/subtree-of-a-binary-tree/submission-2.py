# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #Base case
        if root is None:
            return False
        if subRoot is None:
            return True

        if self.check(root, subRoot): #run helper function to check your current subRoot and root. If it runs, return True
            return True
        return (self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)) #Return the current root's left and comapre it to the subroot while recursively calling itself to check the if statement again. Same for the right
        
    
    def check(self, root: Optional[TreeNode], subRoot: Optonal[TreeNode]) -> bool:
        if not root and not subRoot: #Reach the end of the root and subRoot
            return True
        #Check to see if root and subRoot exists. And if the current root value is equal to the subRoot current value. Then recursively call itself to check to see if the root's left and subRoot's left is the same, and do it for the right as well. 
        if root and subRoot and root.val == subRoot.val:
            return (self.check(root.left, subRoot.left) and self.check(root.right, subRoot.right))
        
        #Once you've reached a point where the root is not equal to the subRoot
        return False