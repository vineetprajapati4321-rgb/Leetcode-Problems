class Solution:
    def isBalanced(self, root):

        self.ans = True

        def height(root):
            if not root:
                return 0

            left = height(root.left)
            right = height(root.right)

            if abs(left - right) > 1:
                self.ans = False

            return 1 + max(left, right)

        height(root)

        return self.ans