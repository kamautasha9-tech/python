# functions with parameters an arguments

def greet(name):
    print("Hi",name)
    
    print("Goodmorning",name,"Welcome to modcom")

greet("Natasha")

# function to add two numbers
def add(num1,num2):
    sum=num1+num2
    print("the sum is",sum)

add(20,60)
add(30,80)

def subtract(num1,num2):
    subtract=num1-num2
    print("the subtract is",subtract)
subtract(80,30)

def multiply(num1,num2):
    multiply=num1*num2
    print("the multiple is",multiply)
multiply(80,30)

def divide (num1,num2):
    divide=num1/num2
    print("the division is",divide)
divide(80,30)

def modulus (num1,num2):
    modulus=num1%num2
    print("the modulus is",modulus)
modulus(80,30)

def floordivision(num1,num2):
    floordivision=num1/num2
    print("the floordivision is",floordivision)
floordivision(80,30)

def simpleinterest(principle,rate,time):
    simpleinterest=principle * rate/100* time
    print("the simple interest is" ,simpleinterest)
simpleinterest(80,30,5)

def area (length,width):
    area=1/2*length*width
    print("the area is",area)
area(60,80)

def bodymassindex(height,weight):
    bodymassindex=height/weight
    print("the bodymassindex",bodymassindex)
bodymassindex(100,50)