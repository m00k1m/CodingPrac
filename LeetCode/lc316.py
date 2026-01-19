"""
316. Remove Duplicate Letters

Given a string s, remove duplicate letters so that every letter appears once and only once. You must make sure your result is the smallest in lexicographical order among all possible results.

Example 1:
Input: s = "bcabc"
Output: "abc"

Example 2:
Input: s = "cbacdcbc"
Output: "acdb"
 
Constraints:
1 <= s.length <= 104
s consists of lowercase English letters.

Note: This question is the same as 1081: https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/
"""

class Solution:
    def removeDuplicateLetters(self, s: str) -> str:

        # 제한조건 확인
        if not (1 <= len(s) <= 10**4):
            raise ValueError("Constraint Error!")
        
        s = s.lower()
        
        # 문자열의 각 문자가 마지막으로 등장한 인덱스 저장
        last_seen = {}
        for i, char in enumerate(s):
            last_seen[char] = i

        seen = []
        output = []

        # 중복된 원소 제거 및 사전순으로 정렬
        for i, char in enumerate(s):
            if char in seen:
                continue

            while output and (output[-1] > char) and (last_seen[output[-1]] > i):
                x = output.pop()
                seen.remove(x)
            
            output.append(char)
            seen.append(char)

        output_str = "".join(output)

        return output_str

solver = Solution()

res = solver.removeDuplicateLetters("cbacdcbc")

print(res)
