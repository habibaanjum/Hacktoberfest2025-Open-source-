class Solution(object):
    def successfulPairs(self, spells, potions, success):
        """
        :type spells: List[int]
        :type potions: List[int]
        :type success: int
        :rtype: List[int]
        """
        from bisect import bisect_left
        
        potions.sort()
        m = len(potions)
        result = []
        
        for spell in spells:
            required = (success + spell - 1) // spell  # ceiling division
            idx = bisect_left(potions, required)
            result.append(m - idx)
        
        return result
