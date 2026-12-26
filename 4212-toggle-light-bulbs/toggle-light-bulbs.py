from typing import List

class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        state = [False] * 101
        
        for b in bulbs:
            state[b] = not state[b]
            
        return [i for i in range(1, 101) if state[i]]