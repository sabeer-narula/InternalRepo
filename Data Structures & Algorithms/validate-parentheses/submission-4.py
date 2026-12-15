class Solution:
    def isValid(self, s: str) -> bool:

        if len(s) % 2 != 0:
            return False

        pairings = {
            "(":")",
            "[":"]",
            "{":"}"
        }

        stack = []

        for paren in s:
            if paren in pairings:
                stack.append(paren)
            elif not stack or paren != pairings[stack.pop()]:
                return False
        return not stack
                   