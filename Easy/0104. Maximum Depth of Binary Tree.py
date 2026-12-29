# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        return self.wrapper(root, 0)
        
    def wrapper(self, node: TreeNode | None, counter) -> int:
        if(node == None):
            return counter
        else:       
            counter += 1
            return max(self.wrapper(node.left, counter), self.wrapper(node.right, counter))