class Solution:
    def isPalindrome(self, s: str) -> bool:
        sAlNum = [ch.lower() for ch in s if ch.isalnum()]
        return sAlNum == sAlNum[::-1]