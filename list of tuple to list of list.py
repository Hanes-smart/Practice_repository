a = [(0,1),(1,2),(2,3),(3,4)]
res = [list(i) for i in a ]
print(res)

res1 = list(map(list,a))
print(tuple(res1))

print(tuple(a))

b = ['a','b','c','d','e']

def sum(target):
    nums = [2,11,7,15]
    for i in range(0,len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j] == target:
                return[i,j]

print(sum(9))


class Solution:
    def twoSum(self, nums, target):
        num_dic = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_dic:
                return [num_dic[complement], i]
            num_dic[num] = i


s = Solution()
print(s.twoSum([2, 7, 11, 15], 9))
print(s.twoSum([3, 2, 4], 6))
print(s.twoSum([3, 3], 6))
print(s.twoSum([2, 5, 5, 11], 10))


