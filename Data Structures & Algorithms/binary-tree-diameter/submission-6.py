# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        #       1
        #.    2.   
        #   4.  5
        #. 6
        # 7
        # diameter = 0
        # left = PO(2) => PO(4) => PO(6) => PO(7) => 1
        # PO(6) = 2, PO(4) = 3, PO(2) => diameter = 4

        if not root:
            return 0

        diameter = 0

        def postOrder(node):
            if not node:
                return 0
            nonlocal diameter
            left = postOrder(node.left)
            right = postOrder(node.right)

            diameter = max(diameter, left + right)

            return 1 + max(left, right)
        postOrder(root)
        return diameter