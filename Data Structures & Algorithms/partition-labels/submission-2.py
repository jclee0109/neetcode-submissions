class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        counter = dict()

        for i, c in enumerate(s):
            counter[c] = i
        
        start = 0
        end = 0
        result = []

        for i, c in enumerate(s):
            end = max(end, counter[c])

            if end <= i:
                result.append(end-start+1)
                start = end + 1
            
        return result
