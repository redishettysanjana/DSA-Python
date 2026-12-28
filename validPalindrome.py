class Solution(object):
    def isPalindrome(self, s):

        s = s.lower()
        cleaned = ""

        for i in s:
            if i.isalnum():
                cleaned += i

        return cleaned == cleaned[::-1]