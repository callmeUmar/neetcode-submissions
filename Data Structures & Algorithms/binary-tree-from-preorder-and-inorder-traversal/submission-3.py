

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

            root = preorder[pos]                # next root's number
            pos += 1                            # move on for the next call
            node = TreeNode(root)               # turn the number into a node
            mid = hmap[root]                    # where it sits in inorder

            node.left = helper(l, mid - 1)      # build everything before mid
            node.right = helper(mid + 1, r)     # build everything after mid
            return node

        return helper(0, len(inorder) - 1)


