"""
시간초과로 실패한 버전

"""

from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:

        if not (1 <= len(height) <= 2 * 10**4):
            raise ValueError('Constraint Error!')
        
        n = len(height)
        water = 0
        forWall = height[0]

        for i in range(1, n):
            if height[i] > forWall:
                forWall = height[i]
            bacWall = 0

            for j in range(i + 1, n):
                if height[j] > bacWall:
                    bacWall = height[j]
            if height[i] <= forWall and height[i] <= bacWall:
                if forWall >= bacWall:
                    water += (bacWall - height[i])
                else:
                    water += (forWall - height[i])
            
        return water

solver = Solution()

res = solver.trap([4,2,0,3,2,5])

print(res)
