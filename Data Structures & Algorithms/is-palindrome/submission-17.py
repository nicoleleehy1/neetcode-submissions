class Solution:
    def isPalindrome(self, s: str) -> bool:
        # no need for halfway point, just need start and end pointers -> when crosses, can say meet halfway
        start = 0
        end = len(s) - 1
        while start < end:
            while start < end and not s[start].lower().isalnum():
                start += 1
            while start < end and not s[end].lower().isalnum():
                end -= 1
            if s[start].lower() != s[end].lower():
                return False

            start += 1
            end -= 1
        return True    
