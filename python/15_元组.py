# 元组
a = (1,2,3)

index = 0
while(index < len(a)):
    print(a[index])
    index += 1

print(a.index(1))

a_type = type(a)
print(a_type)


print(max(a))
print(min(a))

b = ("cc", True, 12)
for item in b:
    print(item)
    print(*b)
