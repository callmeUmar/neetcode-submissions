class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cnt = []

        def helper(node):
            if node == None:
                return
            helper(node.left)         
            cnt.append(node.val)      
            helper(node.right)          

        helper(root)           
        return cnt[k - 1]  
               