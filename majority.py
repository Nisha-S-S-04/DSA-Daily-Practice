class Solution:
    def majorityElement(self, nums):
        candi = None
        count = 0

        for num in nums:

            if count == 0:
                candi = num 

            if num == candi:
                count +=1
            else:
                count -=1

        return candi
nums=[7,0,0,1,7,2,7,7,7]
obj = Solution()
result = obj.majorityElement(nums)
print("Majority Element:",result)
    