class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        n = len(triplets)
        
        cur = [float("-inf")]*len(target)

        for i in range(n):
            next_tr = triplets[i]
            swap_flag = False

            for t in range(len(target)):
                # next_tr에서 하나라도 커지면 stop
                if next_tr[t] > target[t]:
                    swap_flag = False
                    break
                
                if cur[t] < next_tr[t]:
                    swap_flag = True

            if swap_flag:
                cur = list(map(max, cur, next_tr))

        for i in range(len(target)):
            if cur[i] != target[i]:
                return False
        return True
        
            
                