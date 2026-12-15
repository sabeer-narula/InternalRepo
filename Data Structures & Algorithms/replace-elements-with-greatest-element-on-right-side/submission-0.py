class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        """
        
        """
        maxVal = -1
        newArr = [-1]*len(arr)
        for i,j in enumerate(list(reversed(arr))):
            newArr[i] = maxVal
            maxVal = max(maxVal, j)
        return list(reversed(newArr))
            
            