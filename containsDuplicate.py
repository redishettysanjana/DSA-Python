class Solution(object):
    def containsDuplicate(self, nums):

        original_length = len(nums)

        unique_length = len(set(nums))

        return original_length != unique_length