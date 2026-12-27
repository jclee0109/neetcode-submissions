class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        
        counts = defaultdict(int)

        # counts = Counter(hand)
        for num in hand:
            counts[num] += 1

        for num in sorted(counts):
            while counts[num] > 0:
                for card in range(num, num+groupSize):
                    if counts[card] == 0:
                        return False

                    counts[card] -= 1
        
        return True
        


        
