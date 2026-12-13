class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # 어디서 시작해야 원형으로 한 바퀴 돌 때 누적합이 한 번도 음수가 안 되는가?
        total = tank = start = 0
        for i in range(len(gas)):
            diff = gas[i] - cost[i]
            total += diff
            tank += diff
            if tank < 0:
                start = i + 1
                tank = 0
        return start if total >= 0 else -1