# s = "samyak      jain    is going to    successful in next     30 days for               sure"
# # s = "   python developer  backend   "
# n = len(s)
# start = end = n-1
# new_s =  ''
# while end > 0:
#     if not s[start].isalnum():
#         new_s += s[start:end]
#         end = start
#     start -=1
#
# print(new_s)


# gas  = [5, 1, 2, 8, 2]
#
# cost = [6, 2, 1, 9, 2]
# gas = [1,2,3,4,5]
# cost = [3,4,5,1,2]
#
#
# if sum(gas) >= sum(cost):
#     station = 0
#     current_tank = 0
#     for i in range(len(gas)):
#         if current_tank < 0:
#             current_tank = 0
#             station = i
#         else:
#             current_tank = current_tank - cost[i] + gas[i]
#     print(station)
# else:
#     print(-1)
#
# height = [7, 2, 8, 4, 7]
# # height = [1,8,6,2,5,4,8,3,7]
# # height = [2, 100, 100, 2]
# max_area = 0
# end = len(height) - 1
# area = 0
# start = 0
# while start < end:
#     area = (end - start) * min(height[start], height[end])
#     if area > max_area:
#         max_area = area
#         area = 0
#     if height[start] > height[end]:
#         end -= 1
#     else:
#         start += 1
# print(max_area)
#
def romanToInt(s: str) -> int:
    value = 0
    data = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }
    # value += data.get(s[0])
    for i in range(1, len(s)):
        if data.get(s[i - 1]) < data.get(s[i]):
            value -= data.get(s[i - 1])
        else:
            value += data.get(s[i - 1])
    return value + data.get(s[-1])


# print(romanToInt("MMMDCCXLIX"))
roman_list = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I")
]


def intToRoman(num: int) -> str:
    result = ""
    while num != 0:
        # while str(num)[0] not in ["4", "9"]:
        # for i in range(len(str(num))):
        # find nearest possible roman map
        nrst_roman = find_nearest_roman_map(num)
        if nrst_roman:
            result += nrst_roman[1]
            num -= nrst_roman[0]
    return result


def find_nearest_roman_map(value):
    for i in range(len(roman_list)):
        if value - roman_list[i][0] >= 0:
            return roman_list[i]


# print(intToRoman(3749))


def longestCommonPrefix(strs: list[str]) -> str:
    # suppose strs[0] longest common prefix h
    prefix = strs[0]
    new_prefix = ""
    for i in range(len(prefix)):
        data = check_ele_exist_in_each_str(prefix[i], i)
        if not data:
            break
        else:
            new_prefix += prefix[i]
    return new_prefix


def check_ele_exist_in_each_str(ele, position):
    for i in range(len(strs)):
        if not len(strs[i]) - 1 >= position:
            return False
        if strs[i][position] != ele:
            return False
    return True


# strs = ["flower","flow","flight"]
# strs = ["dog","racecar","car"]
# strs = ['samyak','samosa','samasya', 'samshad']
strs = ["ab", "a"]


# print(longestCommonPrefix(strs))

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        counter = {}
        for letter in magazine:
            counter[letter] = counter.get(letter, 0) + 1

        for let in ransomNote:
            if counter.get(let, 0) <= 0:
                return False
            counter[let] = counter.get(let, 0) - 1

        return True

    def isHappy(self, n: int) -> bool:
        '''
        Stop OVER-THINKING the sh#t out of every question!!
        if N == 1: return True [Happy Number]
        if N repeats itself (that means there's a cycle not ending in 1): return False [Not Happy Number]
        keep a record of N (in a seen set)
        update N to sum of square of digits
        Submit
        Congratulations on your offer from Google!!
        '''
        data = []
        str_number = str(n)
        new_n = 0
        while new_n >= 0:
            for i in range(len(str_number)):
                new_n += (int(str_number[i])) ** 2
            if new_n == 1:
                return True
            if new_n in data:
                return False
            else:
                data.append(new_n)
            str_number = str(new_n)

    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        start = 0
        end = 0
        result = 0
        min_len = float("inf")
        n = len(nums)
        while end < n or result >= target:
            if result < target:
                result += nums[end]
                end += 1
            else:
                curr_len = end - start
                min_len = min(curr_len, min_len)
                result -= nums[start]
                start += 1
        return min_len if min_len != float("inf") else 0


    def create_tree(self,lst:list):
        class Node:
            def __init__(self, val, left =None, right = None):
                self.val = val
                self.left = left
                self.right = right

        left_node = None
        right_node = None
        root = None
        for i in range(len(lst)):
            root.val = lst[i]
            root.right
            if i == 0:
                root = Node(lst[i],left_node,right_node)
            # else:

    def totalFruit(self, fruits: list[int]) -> int:
        start = 0
        end = 0
        rsult = 0
        unq = {}
        # for i in range(len(fruits)):

    def maxScore(self, cardPoints: list[int], k: int) -> int:
        curr_sum = 0
        result = 0
        for i in range(k):
            curr_sum += cardPoints[i]
        result = max(curr_sum, result)
        ele = -1
        while ele + k >= 0:
            curr_sum = curr_sum - cardPoints[k + ele] + cardPoints[ele]
            ele -= 1
            result = max(curr_sum, result)
        return result


obj = Solution()
# print(obj.canConstruct("a","b"))
# print(obj.isHappy(19))
# nums = [2,3,1,2,4,3]
# target = 7

# fruits = [1,2,3,2,2]
# fruits = [0,1,2,2]
# print(obj.totalFruit(fruits))

# cardPoints = [1,2,3,4,5,6,1]
# k = 3
cardPoints = [9,7,7,9,7,7,9]
k = 7
print(obj.maxScore(cardPoints,k))

# target = 11
# nums = [1,1,1,1,1,1,1,1]

# print(obj.minSubArrayLen(target, nums))

# count = 0
# curr_ele = 1
# k = 2
# a = [1,1,1,2,3,4,4,4,5]
# j = 0
# for i in range(1,len(a)):
#     if curr_ele == a[i]:
#         count +=1
#         print(curr_ele,"-------->", count)
#
#         if count > k:
#             print(f"we need to shift element {curr_ele} to last")
#             print(f"slow pointer at {j}")
#             a[i-1] = a[i]
#             # a[i] = "*"
#             print(a)
#         else:
#             j = i
#         # print(curr_ele)
#     else:
#         curr_ele = a[i]
#         count = 1
#         print("else wale",curr_ele, count)
#
#     # a[i-1] = a[i]
#     # a[i] = "*"
#     # print(a)


