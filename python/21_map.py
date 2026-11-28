

arr = [6,2,3]

# map
result = map(lambda x: x * 2, arr)
print(list(result))

# filter
result = filter(lambda x: x > 1, arr)
print(list(result))

# sorted
result = sorted(arr, reverse=False)
print(result)

# reduce
from functools import reduce

result = reduce(lambda x, y: x + y, arr, 10)
print(result)

str_arr = ["ab", "cd", "ef"]
result = reduce(lambda x, y: x + y, str_arr)
print(result)