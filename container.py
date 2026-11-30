class Student:
    def __init__(self,name):
        self.name=name
    
class Department:
    def __init__(self):
        self.student=[]
    
    def add_student(self,s):
        self.student.append(s)
        
    def show(self):
        for s in self.student:
            print(s.name)
d=Department()
d.add_student(Student("hrshk"))
d.add_student(Student("om"))
d.show()      