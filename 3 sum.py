class Solution:
    def threeSum(self, nums: list) -> list[list]:
        result = set()
        n = len(nums)

        for i in range(n):
            for j in range(i + 1,n):
                for k in range(j+1,n):
                    if nums[i]+nums[j]+nums[k] ==0:
                        triplet = tuple(sorted([nums[i],nums[j],nums[k]]))
                        result.add(triplet)
        return [list(t) for t in result]
        
nums = [2,-2,0,3,-3,5]

obj = Solution()
answer = obj.threeSum(nums)
print("Triples:",answer)