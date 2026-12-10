class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
            """
            nums = [3,4,5,6]
            target = 7
            return [0, 1] bc 3+4=7

            naive approach:
            we iterate through nums in 2 nested for loops
            the good: O(1) additonal memory
            the very very bad: O(n^2) time complexity

            the better approach:
            we use a hashmap to keep track of all the numbers that we have seen
            lookup in a dictionary / hash map = O(1)
            we iterate through the array once, keep track of all numbers, and do O(1) looksup to find the missing number
            O(n) space, O(n) time
            """

            vals = {}

            for i, j in enumerate(nums):
                if target-j in vals:
                    return [vals[target-j], i]
                else:
                    vals[j] = i
            return 

