# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None
        temp = root
        x = temp.left
        temp.left = temp.right
        temp.right = x
        self.invertTree(temp.right)
        self.invertTree(temp.left)
        return root

        