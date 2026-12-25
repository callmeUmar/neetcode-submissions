class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def same(p, q):
            if not p and not q:
                return True
            if not p or not q or p.val != q.val:
                return False
            return same(p.left, q.left) and same(p.right, q.right)

        if not root:
            return False
        if same(root, subRoot):
            return True
                
        return self.isSubtree(root.right , subRoot) or self.isSubtree(root.left , subRoot)
                



        

