# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        #hash of each node and its tilt
        #each node, explore left, calc sum, explore right,calc sum
        #calc diff and return it to parent
        #on unwind, calc sum of tilt
        tilts = []
        def trav(node):
            if not node:
                return 0
            
            
            left = trav(node.left)
            right = trav(node.right)
            tilts.append(abs(left - right))
            return left + right + node.val
    
        trav(root)
        print(tilts)
        return sum(tilts)