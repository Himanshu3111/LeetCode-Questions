class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        i = len(s) - 1

        # step 1: skip spaces at the end
        while i >= 0 and s[i] == " ":
            i -= 1

        # step 2: count the letters of the last word
        length = 0
        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1

        return length
