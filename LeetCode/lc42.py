"""
42. Trapping Rain Water

Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.
 
Example 1:
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.

Example 2:
Input: height = [4,2,0,3,2,5]
Output: 9
 
Constraints:
n == height.length
1 <= n <= 2 * 104
0 <= height[i] <= 105
"""

from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        
        # 제한조건 확인
        if not (1 <= len(height) <= 2 * 10**4):
            raise ValueError("Constraint Error!")
        
        for x in height:
            if not (0 <= x <= 10**5):
                raise ValueError("Constraint Error!")

        if len(height) < 3:
            # 물이 고일 수 없는 경우 : 리스트가 비었거나 두 칸 이하
            return 0

        water = 0
        forward = 0
        backward = len(height) - 1
        forWall = height[forward]
        bacWall = height[backward]

        # 두 포인터가 만날 때까지 반복
        while forward < backward:
            
            # 앞쪽 벽이 낮으면 forward를 뒤로 한 칸 이동
            if forWall < bacWall:
                forward += 1
                
                # 물이 고이려면 해당 칸의 값이 벽보다 낮아야함
                if height[forward] < forWall:
                    water += (forWall - height[forward])
                else:
                    forWall = height[forward]
            
            # 뒤쪽 벽이 낮으면 backward를 앞으로 한 칸 이동
            else:
                backward -= 1

                if height[backward] < bacWall:
                    water += (bacWall - height[backward])
                else:
                    bacWall = height[backward]
        
        return water
                

solver = Solution()

res = solver.trap([4,2,0,3,2,5])

print(res)