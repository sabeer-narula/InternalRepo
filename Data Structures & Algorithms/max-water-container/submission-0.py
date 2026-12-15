class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
        two pointer approach
        L + R

        calculate current volume of water:
        max water = min(L,R) * (R-L)
        if we find anything greater, we update

        we move the smaller of the two pointers
        '''

        l, r = 0, len(heights)-1
        maxVolume = 0
        while (l<r):
            volume = (r-l)*(min(heights[r], heights[l]))
            if volume > maxVolume:
                maxVolume = volume
            if heights[l] <= heights[r]:
                l+=1
            else:
                r-=1
        return maxVolume
            