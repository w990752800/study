import copy

# 浅拷贝
arr = [1,2,3,[4,5]]
arr1 = copy.copy(arr)
arr1[3][1] = 100
print(arr)

# 深拷贝
arr2 = copy.deepcopy(arr1)
arr2[3][1] = 200
print(arr1)
print(arr2)