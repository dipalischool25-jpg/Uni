#function overwrtting 
class Car:
    def color(self):
        color="red"
        print(color)
    
class Alto(Car):
    def color(self):
        color="blue"
        print(color)
        super().color()
alto=Alto()
alto.color()
