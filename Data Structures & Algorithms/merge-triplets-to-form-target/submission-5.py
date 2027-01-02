class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        n = len(triplets)
        cur = [-float('inf')]*3

        for tr in triplets:
            swap_flag = False
            for i in range(3):
                if tr[i] > target[i]:
                    swap_flag = False
                    break
                
                if cur[i] < tr[i]:
                    swap_flag = True

            if swap_flag:
                cur = list(map(max, cur, tr))
        
        for i in range(3):
            if cur[i] != target[i]:
                return False
        return True


        
        

