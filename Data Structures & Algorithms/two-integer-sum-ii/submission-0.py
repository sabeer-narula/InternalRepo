class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        1-indexed arr of ints sorted (non decreasing)
        O(1) space so no hashmap

        initial thinking:
        two pointers / sliding window
        l = 0, r = 1
        if l + r < target:
            l = r, r += 1
        [1, 2, 2, 3, 5, 6] t = 5
        l = 1, r = 6 = 7
        l = 1, r = 5 = 6
        l = 1, r = 4 = 4
        """

        l, r = 0, len(numbers)-1
        while (l <= r):
            val = (numbers[l] + numbers[r])
            if (val == target):
                return [l+1,r+1]
            elif (val < target):
                l+=1
            else:
                r-=1