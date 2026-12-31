class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""
        
        res = ""

        def expend(left, right):
            while left >=0 and right < len(s) and s[left] == s[right]:
                left -=1
                right +=1

            return s[left + 1: right]

        

        for i in range(len(s)):
            p1 = expend(i, i)
            p2 = expend(i, i + 1)

            if len(res) < len(p1):
                res = p1
            if len(res) < len(p2):
                res = p2
            
        return res