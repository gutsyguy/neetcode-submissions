# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False
        else:
            if self.dfs(root, subRoot):
                return self.dfs(root, subRoot)
            else:
                return (self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot))


    
    def dfs(self, p, q):
        if not p and not q:
            return True
        if p and q and p.val == q.val:
            return self.dfs(p.right, q.right) and self.dfs(p.left, q.left)

        return False
            
        