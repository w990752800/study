# 面向对象
## 实现一个类
### 通过类 实例化 一个 对象

class Person:
    max_age = 100

    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def speak(self, msg):
        print(f"{self.name}, {self.age}, {self.gender}, {msg}")

    @classmethod
    def change_age(cls, age):
        cls.max_age = age

    @staticmethod
    def show_max_age(age):
        return age


Person.change_age(101)

p1 = Person("张三", 12, 1)
p2 = Person("里斯", 15, 0)

print(p1.age)
print(p1.gender)
print(p1.__dict__)

p1.speak("xxxxxxxx")

print(p1.max_age)

print(Person.show_max_age(111))




