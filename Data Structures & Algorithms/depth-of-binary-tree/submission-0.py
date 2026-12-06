# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        max_depth = 0
        def dfs(head):
            if head is None:
                return 0

            
            depth_right = dfs(head.right)
            depth_left = dfs(head.left)
            return 1 + max(depth_right, depth_left)

        d = dfs(root)
        return d



        