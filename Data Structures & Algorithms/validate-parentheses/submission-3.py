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
            else:
                if stack:
                    val = stack.pop()
                    if paren != pairings[val]:
                        return False
                else:
                    return False
        return not bool(stack)
                   