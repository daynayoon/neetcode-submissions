class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # return true if I can reach to last index
        reach = 0
        for i, step in enumerate(nums):
            # i까지 갈 방법이 하나도 없을 때
            if i > reach:
                return False
            # 지금까지 확인한 칸들에서 갈 수 있는 가장 먼 위치
            reach = max(reach, i + step)

        return True