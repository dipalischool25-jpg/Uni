'''class Dict1():
    def __init__(self):
        self.list1=[]
    def add(self,d):
        self.list1.append(d)
    def printList(self):
        for d in self.list1:
            for key,value in d.items():
                print(key,value)
    def merge(self):
        results={}
        for d in self.list1:
            for key,value in d.items():
                if key not in results:
                    results[key] = set()
                results[key].add(value)
        return results
                    
obj=Dict1()

d1 = {"a": 3, "b": 4, "d": 7}
d2 = {"b": 5, "c": 6, "d": 7}
obj.add(d1)
obj.add(d2)
obj.printList()
print(obj.merge())'''



'''Question:
You are given multiple student marks dictionaries. Each dictionary contains subject names as keys and marks as values.
Write a class StudentMarksMerger that allows adding multiple dictionaries and has a method merge_marks() that returns a new dictionary.

This new dictionary should map each subject to a set of all marks students got in that subject.

🎯 Example:
python
Copy
Edit
m1 = {"Math": 90, "English": 85, "Science": 80}
m2 = {"Math": 95, "English": 85, "History": 88}
m3 = {"Science": 80, "Math": 90}

# Expected result from merge_marks():
# {
#   'Math': {90, 95},
#   'English': {85},
#   'Science': {80},
#   'History': {88}
# }'''
'''
class StudentMarksMerger:
    def __init__(self):
        self.marks = []
    def add_marks(self, marksDict):
        self.marks.append(marksDict)
    def merge_marks(self):
        marks1={}
        for m in self.marks:
            for key,value in m.items():
                if key not in marks1:
                    marks1[key]=set()
                marks1[key].add(value)
        return marks1

merge=StudentMarksMerger()
m1 = {"Math": 90, "English": 85, "Science": 80}
m2 = {"Math": 95, "English": 85, "History": 88}
m3 = {"Science": 80, "Math": 90}
merge.add_marks(m1)
merge.add_marks(m2)
merge.add_marks(m3)
print(merge.merge_marks())'''

'''[10pts] Create a LuxuryApartment Class Inheriting from Apartment
You're designing a more specific type of housing called a LuxuryApartment. It should inherit from the Apartment class and include a list of luxury amenities (e.g., pool, gym, rooftop garden).

🚧 Requirements:
Create a class called LuxuryApartment that inherits from Apartment.
The __init__ method should take:
apartment_number (e.g., "Penthouse A")
address (e.g., "99 Skyline Rd")
amenities — a list of strings (e.g., ["pool", "gym", "rooftop garden"])
The __init__ method should:
Call the parent class's __init__ method to initialize apartment_number and address
Store amenities as a new instance variable.
Add a method has_amenity(self, amenity):
This method should return True if amenity exists in the amenities list.
Otherwise, return False.'''

class Apartment:
    def __init__(self,apartment_number,address):
        self.apartment_number = apartment_number
        self.address = address
class LuxuryApartment(Apartment):
    def has_amenity(self, amenity):
        if amenity in  self.amenities:
            return True
        else:
            return False
    def __init__(self,apartment_number,address,amenities):
        super().__init__(apartment_number, address) #super() method is used to take the parents init method while inheriting.
        self.amenities = amenities

'''[8pts] Write code to ask a user to enter a number, storing the value as a variable x. 
In the case that the user does not enter a valid number print a message saying "Not a valid number, try again" 
and re-prompt the user, looping until the user enters a valid number. Once the user has entered a valid number 
print "You entered: XX", where XX is the number the user entered. Hint: use exception handling. 
The exception ValueError is returned by the float method if the input can not be converted to a number.'''
try:
    x = float(input("Enter a number: "))
    print(f"You entered: {x}")
except ValueError:
    print("Not a valid number, try again")

Printing numbers from 1 to 10

def count_up_to(max):
    count=1
    while count <= max:
        yield count
        count= count+1
for numbers in count_up_to(10):
    print(numbers)

#prime numbers 
import math
def fun(n):
    if n<2:
        return False
    flag= True
    for i in range (2,int(math.sqrt(n))+1):
        if n % i ==0:
            flag=False
            break
    return flag
    
print(fun(37))

#prime numbers 
import math
def fun(n):
    if n<2:
        print("number is less than 2")
    for num in range(2,n+1):
        flag= True
        for i in range (2,int(math.sqrt(num))+1):
            if num % i ==0:
                flag=False
                break
        if flag==True:
            print(num)

fun(37)


def fun(max):
    count=1
    while count<=max:
        yield count
        count=count+1
for num in fun(10):
    print(num)

#prime numbers 
import math
def fun(n):
    for num in range(2,n+1):
        flag= True
        for i in range (2,int(math.sqrt(num))+1):
            if num % i ==0:
                flag=False
                break
        if flag==True:
            yield num

for i in fun(37):
    print(i)
