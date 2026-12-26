from collections import deque

class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[list[int]]:
        result = []

        if root is None:
            return []

        queue = deque([root])

        while queue:
            level = []
            n = len(queue)

            for i in range(n):
                node = queue.popleft()
                level.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(level[-1])

        return result