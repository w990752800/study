import copy
import os
import random

# print(copy.__file__)
# print(os.__file__)
# print(random.__file__)

import time
import math
import sys

try:
    os.mkdir("demo")
except Exception as e:
    print(f'程序异常:{e}')

# 洗牌
names = ["网", "打", '大方', "的方法"]
random.shuffle(names)
print(names)


# 休眠
time.sleep(1)
print("ok")

# 获取当前时间
print(time.strftime('%H:%M:%S'))
print(time.strftime('%p %I:%M:%S'))


print(math.sqrt(4))

print(sys.version)

