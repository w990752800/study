


print("欢迎使用本程序")


try:
    age = int(input("请输入你的年龄"))

    if 18 < age < 120:
        print("成年")
    elif 0 < age < 18:
        print("未成年")
    else:
        raise ValueError("请输入正确的年龄")
except Exception as e:
    print(f'程序异常：{e}')
    

