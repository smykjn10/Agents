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
        if not root:
            return

        if root == p or root == q:
            return root

        left_child = self.lowestCommonAncestor(root.left, p, q)
        right_child = self.lowestCommonAncestor(root.right, p, q)
        if left_child and right_child:
            return root
        return left_child or right_child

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

    # leetcode 124
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        '''
        The main challenge is that the maximum path does not necessarily pass through the root. It can start and end at any node in the tree.

        The key observation is that when we stand at a node, there are actually two different values we care about.

        First, we need the best downward path that can be extended to the parent. This is what DFS returns.

        Second, we need to evaluate whether the current node can act as the highest point of a path using both its left and right subtrees. For that, we update a global answer.

        We also ignore negative contributions because including them would only reduce the path sum.

        As a result, every node gets a chance to become the center of the maximum path, while DFS returns only extendable paths to the parent.
        '''
        self.global_max = float("-inf")

        def get_max_path(root):
            if root is None:
                return 0

            left_best = max(0, get_max_path(root.left))
            right_best = max(0, get_max_path(root.right))

            current_inverted_v = root.val + left_best + right_best

            self.global_max = max(self.global_max, current_inverted_v)
            current_straight_line = max(left_best, right_best) + root.val
            return current_straight_line

        get_max_path(root)
        return self.global_max

    def maxProfit(self, prices: List[int]) -> int:
        buy =  float('inf')
        max_profit = 0
        profit = 0
        for i in range(1, len(prices)):
            buy = min(buy, prices[i - 1])
            sell = prices[i]
            profit = sell - buy
            max_profit = max(profit, max_profit)
        return max_profit

    def reverseWords(self, s: str) -> str:
        start = None
        lst = []
        for fast in range(len(s)-1,-1,-1):
            if s[fast] == " " or fast == 0:
                if start is not None:
                    lst.append(s[fast + 1:start + 1])
                    start = None

            elif s[fast] != " " :
                if start is None:
                    start = fast
        # while i < n:
        #
        #     while i < n and s[i] == ' ':
        #         i += 1
        #
        #     start = i
        #
        #     while i < n and s[i] != ' ':
        #         i += 1
        #
        #     if start < i:
        #         words.append(s[start:i])


        return lst #" ".join(lst) # type:ignore

    def longestPalindrome(self, s: str) -> str:

        def is_palindrome(s:str) -> bool:
            print("string to check for palindrome ----------->",s)
            return s == s[::-1]

        start = 0
        runner = 0
        n = end = len(s)
        max_length = 0
        while runner  <= n:

            result = is_palindrome(s[start:end])
            if result:
                return s[start:end]

            # start += 1
            # result = is_palindrome(s[start+1:end])
            # if result:
            #     return s[start+1:end]

            # end -= 1
            result = is_palindrome(s[start:end-1])
            if result:
                return s[start:end-1]
            runner  += 1

    # leetcode 215
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq
        heap = []
        for i in nums:
            if len(heap) < k:
                heapq.heappush(heap, i)
            elif heap[0] < i:
                heapq.heapreplace(heap, i)
        return heap[0]

    # leetcode 1046
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones.sort(reverse=True)
        x = y = None
        for i in range(1,len(stones)):
            if x is not None and y is not None:
                if y < stones[i]:
                    x = y
                    y = stones[i]
                else:
                    x = stones[i]
            else:
                y = stones[i - 1]
                x = stones[i]
            y = y - x
        return y

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import heapq
        from collections import Counter
        heap = []
        counter = Counter(nums)
        for i in nums:
            if len(heap) < k:
                heapq.heappush()


class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.cur_node = root




    def next(self) -> int:
        data = self.cur_node
        # self.cur_node = data.
        return 1

    def hasNext(self) -> bool:
        return True

# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()
# print(param_1)
# print(param_2)

#
solution = Solution()
# # print(solution.lowestCommonAncestor(root,1,2))
#
#
# # print(solution.preOrderTraversal(root))
# print(solution.maxPathSum(root))
#

# s = "the sky is blue"
# s = " Ram   is  software developer     in a good company        "
# print(solution.reverseWords(s))

# s = "bacab"
# print(solution.longestPalindrome(s))


# nums = [3,2,1,5,6,4]
# k = 2
# print(solution.findKthLargest(nums,k))


# stones = [2,7,4,1,8,1]
# stones = [7,6,7,6,9]
# print(solution.lastStoneWeight(stones))

nums = [1,1,1,2,2,3]
k = 2
print(solution.topKFrequent(nums,k))