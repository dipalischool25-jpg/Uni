from learning import Room
class House:
    def __init__(self):
        self.list1=[]
    def addRoom(self,room):
        self.list1.append(room)
    def printRoom(self):
        print(self.list1[0].length) 
        print(self.list1[0].width) 
        print(self.list1[0].roomName) 
room=Room(15,30,"dining")
house=House()
house.addRoom(room)
house.printRoom()