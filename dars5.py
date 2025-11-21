# class Aaa:
#     @staticmethod
#     def hisobla(a,b):
#         return a+b
# print(Aaa.hisobla(5,8))

class Person:
    def __init__(self,name,phone,age):
        self.name=name
        self.phone=phone
        self.age=age


    def info(self):
        print(f"name:{self.name} phone:{self.phone} age:{self.age}")


class Student(Person):
    def __init__(self,name,phone,age,student_id,group_id):
        super().__init__(name,phone,age)
        self.student_id=student_id
        self.group_id=group_id
s1=Student('ali','992551206',12,1,75)

s1.info()