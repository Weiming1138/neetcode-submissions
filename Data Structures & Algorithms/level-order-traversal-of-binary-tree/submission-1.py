# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        res = []
        q = collections.deque() #create a deque []
        q.append(root) #append all root values

        while q: #while q isn't empty
            qLength = len(q) 
            level = [] #keep track of root nodes in current level

            for i in range(qLength): #loop through the current length of q
                node = q.popleft() #node is leftmost value that you popped
                if node: #if node is null
                    level.append(node.val)
                    #add the children of the current node
                    q.append(node.left)
                    q.append(node.right)

            if level: #make sure level is not empty, because level could be null
                res.append(level) #add every level to that result
        
        #and we will keep running the while loop until we popped all values in our queue

        return res
    