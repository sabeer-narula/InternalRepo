class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        profit = 0
        can we find a window where we can improve that profit
        if we compare the first day and the second day, we can see if that improves our profit margin
        we can shift the day based on if the proceeding change improved or worsened our trade
        """

        profit = 0
        l, r = 0, 1
        while (r < len(prices)):
            currProfit = prices[r] - prices[l]
            if currProfit >= profit:
                profit = currProfit
            if prices[r] < prices[l]:
                l = r
                r += 1
            else:
                r += 1
        return profit