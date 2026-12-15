class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        """
        we have to check string t contains string s in its entirety and in the correct ltr order
        gaps are fine, but misordering is not

        we can convert s to a list, and iterate through t with a while loop to find the next letter
        """
        s = list(s)
        print(s)
        while t:
            print(t, s)
            if not s:
                return True
            if s[0] == t[0]:
                s = s[1:]
            t = t[1:]
        return not s

