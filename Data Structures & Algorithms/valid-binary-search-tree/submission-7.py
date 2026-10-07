# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def bst(l,root,r):
            if not root:
                return True
            if root.val <= l or root.val >= r:
                return False
            flag1 = bst(l,root.left,root.val)          
            flag2 = bst(root.val,root.right,r)
            return flag1 and flag2

        return bst(float("-inf"),root,float("inf"))

      