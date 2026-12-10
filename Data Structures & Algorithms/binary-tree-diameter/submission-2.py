# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root is None: #base case
            return 0

        res = 0 #Intitialize result

        #Now assign variables to the helper function and check the left and right of your root
        left = self.length(root.left)
        right = self.length(root.right)

        diameter = left + right #Formula to find diameter
        sub = max(self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right)) #Now recursively run function to find the diameter of left and right subtrees

        return max(diameter, sub) #And update each increase value of sub

    def length(self, root: Optional[TreeNode]) -> int:
            if not root:
                return 0
            
            return 1 + max(self.length(root.left), self.length(root.right))
            # Return the max distance/travel on left and right and compare which one is the most. Then add 1 because of starting root


        