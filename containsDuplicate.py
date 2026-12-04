class Solution(object):
    def containsDuplicate(self, nums):

        original_length = len(nums)

        unique_elements = set(nums)

        unique_length = len(unique_elements)

        if original_length != unique_length:
            return True
        else:
            return False