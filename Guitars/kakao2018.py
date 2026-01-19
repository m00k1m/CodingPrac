"""
Problem 5. Secret Map (2018 KAKAO Recruitment) 
You’ve obtained a secret map that reveals where the treasure is hidden. 
However, the map is encrypted as numbers, so you must decode it to determine the location. 
Fortunately, you also found a note describing how to decode the map. 

Note. 
1. The map is an n x n square grid. Each cell is either a space ‘ ’ or a wall ‘#’ 
2. The final map is obtained by overlaying two maps (call them Map 1 and Map 2). 
3. Map 1 and Map 2 are each given as integer arrays. 
4. For each map, the encoded array stores, for every row, the integer value of the binary number formed by encoding walls as 1 and spaces as 0. 

Write a program that decodes the secret map so you can obtain the treasure. 

Example 1: - 
Input: n = 5,  
arr1 = [9, 20, 28, 18, 11],  
arr2 = [30, 1, 21, 17, 28] - 
Output: [‘#####’, ‘# # #’, ‘### #’, ‘#  ##’, ‘#####’] 

Example 2: - 
Input: n = 6,  
arr1 = [46, 33, 33, 22, 31, 50],  
arr2 = [27, 56, 19, 14, 14, 10] - 
Output:  
[‘######’, ‘###  #’, ‘##  ##’, ‘ #### ‘, ‘ #####’, ‘ ### #’] 

Constraints: 
 1 ≤ n ≤ 16 
 arr1 and arr2 are integer arrays of length n 
 For each element x in these arrays, its binary representation has length at most n; 
i.e., 0 ≤ x ≤ 2n-1 

https://school.programmers.co.kr/learn/courses/30/lessons/17681

"""


def solution(n, arr1, arr2):

    # 제한조건 확인
    if not (1 <= n <= 16):
        raise ValueError("Constraint Error!")
    
    # 십진수를 이진수로 변환하는 함수 정의
    def decToBin(dec:int) -> str:
        if dec == 0:
            return "0"
        res = ""
        while dec > 0:
            res = str(dec % 2) + res
            dec //= 2
        return res
    
    # 주어진 두 배열의 원소를 이진수로 변환
    arr1_bin = []
    for dec1 in arr1:
        arr1_bin.append(decToBin(dec1))

    arr2_bin = []
    for dec2 in arr2:
        arr2_bin.append(decToBin(dec2))

    # 이진수로 변환된 두 배열의 원소 중 길이가 n 미만인 경우 앞을 "0"으로 채움
    for i in range(n):
        if len(arr1_bin[i]) < n:
            arr1_bin[i] = (n - len(arr1_bin[i]))*"0" + arr1_bin[i]
        if len(arr2_bin[i]) < n:
            arr2_bin[i] = (n - len(arr2_bin[i]))*"0" + arr2_bin[i]
    
    # 둘 중 하나라도 1이면 #으로, 둘 다 0이면 공백으로 지도 제작
    answer = []
    for i in range(n):
        x = ""
        for j in range(n):
            if (arr1_bin[i][j] == "1") or (arr2_bin[i][j] == "1"):
                x += "#"
            else:
                x += " "
        answer.append(x)

    return answer

#n = 5
#arr1 = [9, 20, 28, 18, 11]
#arr2 = [30, 1, 21, 17, 28]

n = 6
arr1 = [46, 33, 33 ,22, 31, 50]
arr2 = [27 ,56, 19, 14, 14, 10]

result = solution(n, arr1, arr2)
print(result)
