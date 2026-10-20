
# 作用域
## 全局作用域
## 局部作用域
a = 1
b = True


def fn():
    c = 12
    d = 0.2
    print(a)
    print(b)
    result = type(d)
    print(result)

    return c

fn()


def add(a = 2, b = 5):
    return a + b

result = add(3, 3)

print(result)



