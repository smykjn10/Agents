from typing import Optional, List
from collections import deque


class TreeNode:
    def __init__(self, val: int = 0, left: 'TreeNode' = None, right: 'TreeNode' = None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Builds a binary tree from a level-order (BFS) list of values."""
    if not values:
        return None

    # Initialize the root and a queue to keep track of nodes we need to attach children to
    root = TreeNode(values[0])
    queue = deque([root])

    i = 1  # Pointer for our values array

    while queue and i < len(values):
        current = queue.popleft()

        # Process Left Child
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        i += 1

        # Process Right Child
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        i += 1

    return root


# --- Testing the Environment ---
# Target Sum problem example:
# Tree: [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1]
lst = [-10,9,20,None,None,15,7]
root = build_tree(lst)
print(root)
print("tree is built successfully....................")
# https://www.geeksforgeeks.org/problems/count-pairs-with-given-sum--150253/1

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        node = root
        if node is None:
            return
        if node.left.val in [p, q] and node.right and node.right.val in [p, q]:
            return node.val
        if node.left.val in [p, q]:
            return node.left.val
        if node.right and node.right.val in [p, q]:
            return node.right.val
        return self.lowestCommonAncestor(node.left,p,q) or self.lowestCommonAncestor(node.right,p,q)

    def preOrderTraversal(self,root):
        result = []
        def preOrder(root):
            if not root:
                return
            result.append(root.val)
            preOrder(root.left)
            preOrder(root.right)
        preOrder(root)
        return result

    def maxPathSum(self, root: 'TreeNode') -> int:
        self.global_max = float('-inf')  # Board pe sabse chota number

        def postOrder(root):
            if not root:
                return
            if root.val > 0:

            left = postOrder(root.left)
            right = postOrder(root.right)
            if left > 0 or right > 0:
                return max(left,right) + root.val
            else:
                return root.val
        data = postOrder(root)
        if data:
            self.global_max = max(self.global_max, self.global_max + data)


        # apna post-order DFS function yahan banega

        return self.global_max


solution = Solution()
# print(solution.lowestCommonAncestor(root,1,2))


# print(solution.preOrderTraversal(root))
print(solution.maxPathSum(root))

