class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        hmap = {}
        pos = 0

        for i, k in enumerate(inorder):
            hmap[k] = i

        def helper(l, r):
            nonlocal pos
            if l > r:
                return None

            root = TreeNode(preorder[pos])
            pos += 1
            mid = hmap[root.val]

            root.left = helper(l, mid - 1)
            root.right = helper(mid + 1, r)
            return root

        return helper(0, len(preorder) - 1)