"""
70. Climbing Stairs

You are climbing a staircase. It takes n steps to reach the top.
Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?

Example 1:
Input: n = 2
Output: 2
Explanation: There are two ways to climb to the top.
1. 1 step + 1 step
2. 2 steps

Example 2:
Input: n = 3
Output: 3
Explanation: There are three ways to climb to the top.
1. 1 step + 1 step + 1 step
2. 1 step + 2 steps
3. 2 steps + 1 step

Constraints:
1 <= n <= 45

"""

class Solution:
    def climbStairs(self, n: int) -> int:
        # n : 전체 계단 개수
        # m : 계단을 2칸씩 올라가는 횟수
        # k : 계단을 2칸씩 m번 올라갈 때 한 칸씩 올라가야 할 계단의 개수
        if n <= 0:
            return 0

        # Combination 계산 위해 팩토리얼을 계산하는 함수 정의
        def factorial(d):
            if d == 0 or d == 1:
                return 1
            return d * factorial(d - 1)
        
        # 중복계산을 막기 위해 각 팩토리얼값을 미리 계산
        # factList = [0! 1! 2! 3! 4! ...]
        factList = [factorial(i) for i in range(n + 1)]

        def combination(a, b):     # aCb 계산
            if a == b or b == 0:   # nCn or nC0 = 1
                return 1
            return int(factList[a] / (factList[b] * factList[a - b]))
        
        m_max = n // 2
        count = 0
        for m in range(m_max + 1):
            k = n - 2 * m
            count += combination(m + k, m)
        
        return count
    
sol = Solution()
print(sol.climbStairs(5))
