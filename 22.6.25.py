'''import mymodule as m
m.fun()
print(m.x)'''

twice=lambda x:x*2
print(twice(5))

#error handeling 
#has 2 keywords - try and except 

x=3
print(10)
try: 
    print(x)
except:
    print("you have not given the value of x")
print(11)

x=int(input("enter your data"))
y=int(input("enter your second number"))
try:
    a=x/y
    print(a)
except:
    print("please don't divide by zero")

#types of errors 
#1. value error 
#2.name error 
try:
    print(x)
except NameError:
    print ("Name error detected??")
except:#general 
    print("general error")
else:
    print("this will only print if thr try function works")
#3.zero division error
try:
    x=10
    y=0
    a=x/y
    print("the result is: ",a)
except ZeroDivisionError:
    print("there is an error. please dont divide by zero")
 
#4.general error 
try:
    x=10
    y=0
    a=x/y
    print("the result is: ",a)
except ZeroDivisionError:
    print("there is an error. please dont divide by zero")
except:
    #general error 
    print("succesful division")
finally: #will always execute however else will only work if try is working
    print("output:...")


#syntax error 
#..

#Exception - in built and coustom 
try:
    print(10/0)
except Exception as e:
    print("i found it ",e)

age=19
if age<18:
    raise ZeroDivisionError("This is an exception and u can't vote ")
else:
    print("You are eliglibe for vote")