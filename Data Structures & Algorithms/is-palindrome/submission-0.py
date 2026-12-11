class Solution:
    def isPalindrome(self, s: str) -> bool:
        baseString = ("".join(c for c in s if c.isalnum())).lower()
        return baseString == baseString[::-1]