


def add(x, y):
    return x + y

def sub(x, y):
    return x - y


result = add(1, 2)
print(result)

result = sub(1, 2)
print(result)


def calculate(fn, x, y):
    return fn(x, y)

result = calculate(add, 1, 2)
print(result)

result = calculate(sub, 1, 2)
print(result)

result = calculate(lambda x, y: x * y, 1, 2)
print(result)



