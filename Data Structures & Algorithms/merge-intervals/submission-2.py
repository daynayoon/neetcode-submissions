class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # merge all overlapping intervals
        # [1, 3], [1, 5],[6, 7]
        res = []
        intervals.sort()

        for i, j in intervals:
            if res and i <= res[-1][1]:
                # if j > res[-1][1]:
                #     res[-1] = [res[-1][0], j]
                res[-1][1] = max(res[-1][1], j)
            else:
                res.append([i, j])
        
        return res