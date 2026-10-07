# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:

        def dfs(root,val,prev):
            if not root:
                if val > prev.val:
                    prev.right = TreeNode(val)
                else:
                    prev.left = TreeNode(val)
            elif root.val > val:
                dfs(root.left,val,root)
            else:
                dfs(root.right,val,root)
        


        if not root:
            return TreeNode(val)
        dfs(root,val,root)
        return root