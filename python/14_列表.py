
# list
a = [1,2,3]
b = ["a", "b", "c"]
c = []
d = list()

print(a)
print(b)
print(c)
print(len(a))

a.append(4)

print(a)

del a[2]

print(a)

index = 0
while(index < len(a)):
    print(a[index])
    index += 1

print("======")

for item in a:
    print(item)


