# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        stack = []
        root = TreeNode(preorder[0])
        stack.append(root)

        for index in range(1, len(preorder)):
            node = TreeNode(preorder[index])
            if node.val < stack[-1].val:
                stack[-1].left = node
                stack.append(node)

            elif node.val > stack[-1].val:
                while stack and node.val > stack[-1].val:
                    popped = stack.pop()
                popped.right = node
                stack.append(node)

        

        return root

