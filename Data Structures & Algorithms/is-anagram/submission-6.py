from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # countS = Counter(s)
        # countT = Counter(t)
        # return countS == countT
        dictS = {}
        dictT = {}
        for i in set(s):
            dictS[i] = s.count(i)
        for j in set(t):
            dictT[j] = t.count(j)

        return dictS == dictT

        