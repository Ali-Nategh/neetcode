from typing import Optional
from typing import List


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def convertListToTreeNode(self, l: List):
        if len(l) == 0:
            return None
        root = TreeNode(l[0])
        queue = [root]
        i = 1
        while i < len(l):
            node = queue.pop(0)
            if l[i] is not None:
                node.left = TreeNode(l[i])
                queue.append(node.left)
            i += 1
            if i < len(l) and l[i] is not None:
                node.right = TreeNode(l[i])
                queue.append(node.right)
            i += 1
        return root


class Solution:
    def replace_function(self, arr: List[int]) -> int:
        self.answer = ""

        return self.answer


s = Solution()

print(
    s.replace_function(111),
    "=?=",
    111,
)
print(
    s.replace_function(111),
    "=?=",
    111,
)
