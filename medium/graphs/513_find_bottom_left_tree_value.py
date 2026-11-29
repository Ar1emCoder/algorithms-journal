# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findBottomLeftValue(self, root: TreeNode | None) -> int:
        def dfs(node):
            if not node.left and not node.right:
                return (1, node.val)

            left_depth, left_val = dfs(node.left) if node.left else (0, None)
            right_depth, right_val = dfs(node.right) if node.right else (0, None)

            if right_depth > left_depth:
                return (right_depth + 1, right_val)
            else:
                return (left_depth + 1, left_val)

        _, result = dfs(root)
        return result


# Time Complexity: O(n), где n — количество узлов, так как каждый узел посещается ровно один раз.
# Space Complexity: O(h), где h — высота дерева (из-за рекурсивных вызовов стека).
