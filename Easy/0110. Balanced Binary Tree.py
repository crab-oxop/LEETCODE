# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        self.balance = True
        def height (root: Optional[TreeNode]) -> int:
            if root == None:
                return 0
            left = height(root.left)
            right = height(root.right)
            if self.balance:
                self.balance = (abs(left-right) <= 1)
            return max(left, right) +1
        height(root)
        return self.balance