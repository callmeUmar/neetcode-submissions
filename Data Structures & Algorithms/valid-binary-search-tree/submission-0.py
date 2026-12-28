class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def helper(node, low, high):
            if node == None:
                return True
            elif low >= node.val or node.val >= high:
                return False
            else:
                return helper(node.left, low, node.val) and helper(node.right, node.val, high)

        return helper(root, float("-inf"), float("inf"))