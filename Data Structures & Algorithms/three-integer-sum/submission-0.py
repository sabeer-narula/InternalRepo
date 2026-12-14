class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        inputs: unsorted int arr, target is always 0, no guarantee of a triplet
        reqs: find all triplets that sum to 0
        no duplicate triplets, no duplicate indices within a triplet 
        """
        nums.sort()
        triplets = []
        targets = []
        for i, j in enumerate(nums):
            target = 0-j
            if target in targets:
                continue
            targets.append(target)
            l, r = i+1, len(nums)-1
            while (l<r):
                leftVal, rightVal = nums[l], nums[r]
                if (leftVal + rightVal == target):
                    triplets.append([j, leftVal, rightVal])
                    l+=1
                    while l < r and nums[l] == leftVal:
                        l+=1
                elif (leftVal + rightVal < target):
                    l+=1
                else:
                    r-=1
        return triplets


