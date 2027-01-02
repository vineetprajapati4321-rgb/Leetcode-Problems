# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, target: int) -> TreeNode | None:
        new_node=TreeNode(target)
        if root is None:
            return new_node
        curr=root
        while curr:
            if target<curr.val:
                if curr.left is not None:
                    curr=curr.left
                else:
                    curr.left=new_node
                    break
            if target > curr.val:
                if curr.right is not None:
                    curr=curr.right
                else:
                    curr.right=new_node
                    break
        return root