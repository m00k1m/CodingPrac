"""
피보나치였음..

(n=0 -> 1)
n=1 -> 1
n=2 -> 2
n=3 -> 3
n=4 -> 5
n=5 -> 8
n=6 -> 13
...

"""


class Solution:
    def climbStairs(self, n: int) -> int:
        fib = {}

        def getFib(m):
            if m <= 2:
                return m
            
            if m in fib:
                return fib[m]
            
            fib[m] = getFib(m-1) + getFib(m-2)
            return fib[m]
        
        return getFib(n)

sol = Solution()
print(sol.climbStairs(8))    
        
        
        
        


        