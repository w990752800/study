def welcome():
    print("hello world")
welcome()

def order(name):
    print(f"你点了一份什么{name}")
order("xxxx2")
order("xxxx1")

def greet(name, age=20):
    print(f"{name},{age}")
greet(name="wnf")

# 没有限制数量的形参
def order1(*params):
    print(params)
order1(1,2,3,4)

def order2(**params):
    print(params)
order2(name=1,age=2)