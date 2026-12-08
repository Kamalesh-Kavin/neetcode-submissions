# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from typing import List, Optional

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {val: i for i, val in enumerate(inorder)}  # value -> inorder index
        pre_i = 0

        def build(l: int, r: int) -> Optional[TreeNode]:
            nonlocal pre_i
            if l > r:
                return None
            root = TreeNode(preorder[pre_i])
            pre_i += 1
            mid = idx[root.val]
            root.left = build(l, mid - 1)    # must build left before right
            root.right = build(mid + 1, r)
            return root

        return build(0, len(inorder) - 1)