from   collections import *

student = ('Ivan',30)
print(student[0])
print(student[1])

Student = namedtuple('Student',['name','age'])
s1 = Student('Ivan',20)
print(s1.name)