# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root

        while current:
            if p.val > current.val and q.val > current.val: #if p value and q value is greater than current root value
                current = current.right #go down the right subtree
            elif p.val < current.val and q.val < current.val: #if p value and q value is less than current root value
                current = current.left #go down the left subtree
            else:
                return current
