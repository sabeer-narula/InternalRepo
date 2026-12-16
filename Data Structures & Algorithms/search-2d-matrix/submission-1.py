class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        sizeList = len(matrix[0])
        l, r = 0, (len(matrix)*sizeList) - 1
        while l<=r:
            mid = (l+r)//2
            if matrix[mid//sizeList][mid%sizeList] == target:
                return True
            if matrix[mid//sizeList][mid%sizeList] < target:
                l = mid+1
            else:
                r = mid-1
        return False
