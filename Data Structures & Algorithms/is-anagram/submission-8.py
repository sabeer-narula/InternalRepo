class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # countS = Counter(s)
        # countT = Counter(t)
        # return countS == countT

        # dictS = {}
        # dictT = {}
        # for i in set(s):
        #     dictS[i] = s.count(i)
        # for j in set(t):
        #     dictT[j] = t.count(j)

        # return dictS == dictT

        # return sorted(s) == sorted(t)

        dictS = {char: 0 for char in set(s)}
        dictT = {char: 0 for char in set(t)}

        for i in s:
            dictS[i] += 1
        for j in t:
            dictT[j] += 1

        return dictS == dictT

        