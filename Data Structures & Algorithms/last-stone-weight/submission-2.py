class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # two heaviest stones x, t
        # if x == y: destoryed
        # x < y: x destroyed, y = y - x
        # continue til one stone there

        new = [-stone for stone in stones]
        heapq.heapify(new) # min heap

        while len(new) > 1:
            x, y = -heapq.heappop(new), -heapq.heappop(new)
            # if x == y:
            #     continue
            # elif x < y:
            #     heapq.heappush(new, -(y - x))
            if x != y: # x always > y
                heapq.heappush(new, -(x - y))

        return -new[0] if new else 0
