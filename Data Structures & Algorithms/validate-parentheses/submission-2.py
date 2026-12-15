class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        stack = []
        for paren in s:
            if paren == "(" or paren == "{" or paren == "[":
                stack.append(paren)
            else:
                if not stack or (paren == ")" and stack.pop() != "(" or 
                   paren == "]" and stack.pop() != "[" or
                   paren == "}" and stack.pop() != "{"):
                   return False
        return not bool(stack)
                   