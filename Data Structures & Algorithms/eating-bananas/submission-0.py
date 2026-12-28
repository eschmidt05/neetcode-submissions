class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        while l < r:
            m = (l + r) // 2
            if self.isFinishable(piles, h, m):
                r = m
            else:
                l = m + 1
        return l


    def isFinishable(self, piles, h, k) -> bool:
        for pile in piles:
            h -= math.ceil(pile / k)
        return h >= 0    