
class Solution:
    def fourSum(self, nums, target):
        nums.sort()

        result = []
        n = len(nums)

        for i in range(n):

            # Skip duplicate first elements
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, n):

                # Skip duplicate second elements
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                left = j + 1
                right = n - 1

                while left < right:

                    total = (nums[i] + nums[j] +
                             nums[left] + nums[right])

                    if total < target:
                        left += 1

                    elif total > target:
                        right -= 1

                    else:
                        result.append([
                            nums[i],
                            nums[j],
                            nums[left],
                            nums[right]
                        ])

                        left += 1
                        right -= 1

                        # Skip duplicate left elements
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1

                        # Skip duplicate right elements
                        while left < right and nums[right] == nums[right + 1]:
                            right -= 1

        return result

nums = [1,0,-1,0,2,-2]
target = 0
obj = Solution()
result = obj.fourSum(nums,target)
print("The 4 Sum is:",result)