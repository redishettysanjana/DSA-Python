class Solution(object):
    def findValidElements(self, nums):

        result = []

        for i in range(len(nums)):

            if i == 0 or i == len(nums) - 1:
                result.append(nums[i])

            elif nums[i] > max(nums[:i]):
                result.append(nums[i])

            elif nums[i] > max(nums[i+1:]):
                result.append(nums[i])

        return result