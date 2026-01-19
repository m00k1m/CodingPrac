"""
내가 작성한건 아니고 다른 사람이 작성한 코드 가져옴

"""

# 다른 사람이 작성한 코드
def solution_oneline(n, arr1, arr2):
    return [bin(num1 | num2)[2:].zfill(n).replace('1', '#').replace('0', ' ') for num1, num2 in zip(arr1, arr2)]


n = 6
arr1 = [46, 33, 33 ,22, 31, 50]
arr2 = [27 ,56, 19, 14, 14, 10]

result = solution_oneline(n, arr1, arr2)
print(result)
