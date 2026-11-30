# class Engine:
#     def start(self):
#         print("engine started!!")
    
# class Car:
#     def __init__(self):
#         self.engine = Engine()
    
#     def drive(self):
#         self.engine.start()
#         print("car moving")
    
# c= Car()
# c.drive()
    
# class Account:
#     def display(self):
#         print("Account Details!")
    
# class Bank:
#     def __init__(self):
#         self.acc=Account()
    
#     def show(self):
#         self.acc.display()
    
# b=Bank()
# b.show()

# class Calculator:
    
#     @staticmethod
#     def area_rectangle(length, breadth):
#         return length*breadth
# print(Calculator.area_rectangle(6,2))

class Temperature:
    
    @staticmethod
    def celcius_to_fahrenheit(c):
        return (c*9/5)+32
print(Temperature.celcius_to_fahrenheit(88))