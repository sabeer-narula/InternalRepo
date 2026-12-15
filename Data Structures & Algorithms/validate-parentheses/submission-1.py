class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for paren in s:
            if paren == "(" or paren == "{" or paren == "[":
                stack.append(paren)
            else:
                if not stack or (paren == ")" and stack.pop() != "(" or 
                   paren == "]" and stack.pop() != "[" or
                   paren == "}" and stack.pop() != "{"):
                   return False
        if stack:
            return False
        return True
                   