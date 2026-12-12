class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, best = 0, 0
        for right in range(1, len(prices)):
            if prices[right] < prices[left]:
                left = right # window reset to cheaper day
            else:
                best = max(best, prices[right] - prices[left])

        return best
            