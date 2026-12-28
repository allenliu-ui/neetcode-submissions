# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        queue = []
        count = 0
        queue.append((root, -float('inf')))
        while queue:
            node, max_path = queue.pop(0)
            if node.val >= max_path:
                count += 1
            max_path = max(max_path, node.val)
            if node.left:
                queue.append((node.left, max_path))
            if node.right:
                queue.append((node.right, max_path))
        return count