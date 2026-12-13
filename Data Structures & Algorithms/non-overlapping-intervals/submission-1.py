class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        res = 0
        # keep the one that ends earlier
        end = float("-inf")
        for i, j in intervals:
            if i < end:
                res += 1
                end = min(end, j)
            else:
                end = j
        return res