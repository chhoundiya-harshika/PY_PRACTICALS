class Engine:
    def start(self):
        print("engine started!!")
    
class Car:
    def __init__(self):
        self.engine = Engine()
    
    def drive(self):
        self.engine.start()
        print("car moving")
    
c= Car()
c.drive()
        