"""
67. Add Binary

Given two binary strings a and b, return their sum as a binary string.

Example 1:
Input: a = "11", b = "1"
Output: "100"

Example 2:
Input: a = "1010", b = "1011"
Output: "10101"
 

Constraints:
1 <= a.length, b.length <= 104
a and b consist only of '0' or '1' characters.
Each string does not contain leading zeros except for the zero itself.

"""

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        
        # 제한조건 확인
        if not (1 <= len(a) <= 10**4 and 1 <= len(b) <= 10**4):
            raise ValueError("Constraint Error!")
        
        # 주어진 이진수 a를 십진수로 변경
        a_dec = 0
        for i in range(len(a)):
            a_dec += (2**i) * int(a[-i-1])

        # 주어진 이진수 b를 십진수로 변경
        b_dec = 0    
        for i in range(len(b)):
            b_dec += (2**i) * int(b[-i-1])

        # 십진수에서 두 수의 덧셈 수행
        result_dec = a_dec + b_dec

        # 결과가 0이면 0을 바로 반환
        if result_dec == 0:
            return "0"

        # 십진수인 결과를 이진수로 변경
        result_bin = ""
        while result_dec > 0:
            result_bin = str(result_dec % 2) + result_bin
            result_dec //= 2

        return result_bin
    

solver = Solution()

res = solver.addBinary('1010', '1011')

print(res)

