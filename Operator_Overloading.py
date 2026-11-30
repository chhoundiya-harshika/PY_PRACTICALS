# class Student:
#     def __init__(self,marks):
#         self.marks=marks
    
#     def __add__(self,other):
#         return self.marks + other.marks

# s1=Student(99)
# s2=Student(98)
# print(s1+s2)

# class A:
#     def __init__(self,a):
#         self.a=a 
    
#     def __gt__(self,other):
#         return self.a > other.a
   
# a1=int(input("enter a number"))
# a2=int(input("enter a number"))
# if a1 > a2:
#     print("obj a1 is greater!!")
# else:
#     print("obj a2 is greater!!")
    
        
class A:
    def __init__(self,a):
        self.a=a
    
    def __lt__(self, other):
        return "obj1 is less than 2" if self.a < other.a else "obj is less"
    
    def __eq__(self, other):
        return "both are equal" if self.a == other.a else "not equal"
    
obj1= A(int(input("enter obj1")))
obj2= A(int(input("enter obj1")))
print(obj1<obj2)

obj1= int(input("enter obj1"))
obj2= int(input("enter obj1"))
print(obj1==obj2)

        
        