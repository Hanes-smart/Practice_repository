class Solution:
    def searchInsert(self, nums, target):
        f,l,temp = 0 ,len(nums), 0
        while (l > f):
            mid = (f + l) // 2
            if target == nums[mid]:
                temp += 1
                return mid
            elif target > nums[mid]:
                f = mid + 1
            else:
                l =mid - 1

        if temp == 0:
            nums.append(2)
            nums.sort()
            return nums.index(target)

s = Solution()
print(s.searchInsert([1,3,5,7],2))







