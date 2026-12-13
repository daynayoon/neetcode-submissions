class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # return true if I can reach to last index
        reach = 0
        for i, step in enumerate(nums):
            # 최대한 많이 뛰었는데도 i에 못 도달할때
            if i > reach:
                return False
            # 최대한 많이 뛰었을때
            reach = max(reach, i + step)

        return True