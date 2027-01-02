class Solution:
    def sortZeroOneTwo(self, nums):
        nums.sort()
        return nums
    
nums = [0,2,1,0,2,2,1,0]

obj = Solution()
result = obj.sortZeroOneTwo(nums)
print("Sorted Array is",result)