class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        total = 0
        tank = 0
        start = 0

        for i in range(len(gas)):
            diff = gas[i] - cost[i]
            total += diff
            tank += diff

            if tank < 0:
                # start부터 1까지는 출발점이 될 수 없으므로
                # 다음 정류장에서 다시 시작
                start = i+1
                tank = 0
        
        return start if total >= 0 else -1