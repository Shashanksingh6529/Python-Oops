print("Shri Harivansh Radhe Radhe !! ")


class Student: ## This Is The Class :- 
    Subject = "Python"            ## Subject And College And Year Is The Class Property/Attributes :- Python and IIIT Vadodara And 1 Year Is The Value Of The Property :- 
    College = "IIIT Vadodara"
    Year    = "1 Year"


Stu1 = Student() ## This Is The Object Of The Class :- 
Stu2 = Student()

print(Stu1)
print(Stu1.Subject,Stu1.College,Stu1.Year)

print("Hello Mogali")

class Bike:
    pass

b1 = Bike()

class Student:
    name = "Shashank"
    age = 20

s1 = Student()
print(s1.name)


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Mogali", 19)
print(s1.name, s1.age)


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Mogali", 19)
print(s1.name, s1.age)


class Student:
    def __init__(self, name):
        self.name = name

    def say_hello(self):
        print("Hello", self.name)

s1 = Student("Mogali")
s1.say_hello()


s1 = Student("Mogali")
s2 = Student("Rahul")

s1.say_hello()
s2.say_hello()

class Bank:
    def __init__(self, balance):
        self.__balance = balance   # private

    def show_balance(self):
        print(self.__balance)

b = Bank(5000)
b.show_balance()

class Person:
    def show(self):
        print("I am person")

class Student(Person):
    def study(self):
        print("I study Python")

s = Student()
s.show()
s.study()

def add(a, b):
    return a + b

print(add(2, 3))           # 5
print(add("Hello ", "Bro"))  # Hello Bro

class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll:", self.roll)
        print("Marks:", self.marks)

    def is_pass(self):
        if self.marks >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


s1 = Student("Mogali", 32, 85)

s1.display()
s1.is_pass()
