from collections import Counter
class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        arr1dict = dict(Counter(arr1))
        answer = []
        for i in arr2:
            answer += [i]*arr1dict[i]
            arr1dict.pop(i)
        for j in sorted(arr1dict.keys()):
            answer += [j]*arr1dict[j]
        return answer
