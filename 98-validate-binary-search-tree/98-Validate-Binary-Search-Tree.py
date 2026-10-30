# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        bst = [True]
        prev = [None]

        def dfs(node):
            if node is None or bst[0] == False:
                return
            
            dfs(node.left)

            if prev[0] is not None:
                if prev[0] >= node.val:
                    bst[0] = False
            
            prev[0] = node.val
            dfs(node.right)
        
        dfs(root)
        return bst[0]

