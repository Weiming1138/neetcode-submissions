# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #Base case. If there is no starting root, then must be false. But if theres no subroot to compare, then it must be true
        if root is None:
            return False
        if subRoot is None:
            return True
        #create helper function first
        if self.start(root, subRoot): #then create your recursive if condition that uses helper function to check current root and subRoot value. Will return something from helper function
            return True 
            #if it does return something, return true
        return (self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot))
        #recursive call on function's own left and right root and compare it to current subroot. Or statement because if either left or right is the beginning of the subroot's root
        
        

    def start(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot: #returns true if it reaches the end
            return True
        
        if root and subRoot and root.val == subRoot.val: #First check to see if root and subroot exists, then check to see if their values are true.
            return (self.start(root.left, subRoot.left) and self.start(root.right, subRoot.right))
            #otherwise, return recursive call on root's left/right and subroot's left/right. And statement because they both need to be the same. And whenever they aren't the same (ie. root.val == subRoot.val condition), it'll return False
        
        return False 
        #if they aren't return false back up to the isSubtree function