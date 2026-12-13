class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # return true if I can reach to last index
        reach = 0
        for i, step in enumerate(nums):
            if i > reach:
                return False
            reach = max(reach, i + step)

        return True