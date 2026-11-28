
import time

# 用户
users = {
    "张三": "123456",
    "李四": "112233",
    "王五": "332211"
}


username = input("请输入用户名")
password = input("请输入密码")


# 当前时间
now = time.strftime("%Y-%m-%d %H:%M:%S")

if username not in users:
    with open('./log.txt', 'at', encoding='utf-8') as f:
        f.write(f'{now}, {username}, 用户未注册 \n')
        
elif users[username] != password:
    with open('./log.txt', 'at', encoding='utf-8') as f:
        f.write(f'{now}, {username}, 密码不正确 \n')

else:
    print("登录成功")
    with open('./log.txt', 'at', encoding='utf-8') as f:
        f.write(f'{now}, {username}, 登录成功 \n')