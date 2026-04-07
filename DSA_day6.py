#Write a program to compress a string by replacing consecutive characters with their counts
#Logic:Use loops to count consecutive characters and create the compressed string
#Sample Input:aaabbbcccc
#Expected Output:a3b3c4
s = "aaabbbcccc"
str2 = ""

i = 0
while i < len(s):
    count = 1
    j = i + 1

    while j < len(s) and s[i] == s[j]:
        count += 1
        j += 1

    str2 = str2 + s[i] + str(count)   

    i = j   

print(str2)





#Reverse Each Word in a string
#Logic:Split the string into words ,reverse each word and join them back together
#Input:"Hello World"
#Output:olleH dlroW
str="Hello World"
b=str.split()
for i in b:
    print(i[::-1],end=" ")



#ABSTRACTION
from abc import ABC, abstractmethod

class Help4code(ABC):
    @abstractmethod
    def training(self):
        pass

    @abstractmethod
    def placement(self):
        pass


class Ashish(Help4code):
    def training(self):
        print("Ashish gives training")

    def placement(self):
        print("Ashish handles placement")


class Ayansh(Help4code):
    def training(self):
        print("Ayansh gives training")

    def placement(self):
        print("Ayansh handles placement")


class Prashant(Help4code):
    def training(self):
        print("Prashant gives training")

    def placement(self):
        print("Prashant handles placement")


obj1 = Ashish()
obj1.training()
obj1.placement()

obj2 = Ayansh()
obj2.training()
obj2.placement()

obj3 = Prashant()
obj3.training()
obj3.placement()



# Abstraction
from abc import ABC, abstractmethod

class Irctc(ABC):  # abstract class
    @abstractmethod
    def bookTicket(self):
        pass


class MakeMyTrip(Irctc):
    def bookTicket(self):   # FIX: added self
        print("=================================")
        print("Welcome to makemytrip.com")
        source = input("Enter a source station name: ")
        destination = input("Enter destination name: ")
        date = input("Enter date: ")
        print("=================================")


class GoIbibo(Irctc):
    def bookTicket(self):
        print("=================================")
        print("Welcome to goibibo.com")
        source = input("Enter a source station name: ")
        destination = input("Enter destination name: ")
        date = input("Enter date: ")
        print("=================================")


class Yatra(Irctc):
    def bookTicket(self):
        print("=================================")
        print("Welcome to yatra.com")
        source = input("Enter a source station name: ")
        destination = input("Enter destination name: ")
        date = input("Enter date: ")
        print("=================================")


# Objects
m = MakeMyTrip()
m.bookTicket()

g = GoIbibo()
g.bookTicket()

y = Yatra()
y.bookTicket()




#Encapsulation
_(Public)
__a(private)
class Base: #parent class
    def __init__(self):
        print("Parent class constructor called")
        self.a="prashant" #public class member
        self.__c="Ashish" #private class member
# #creating a derived class/child class
class Derived(Base):
    def __init__(self):
        #calling constructor of base class
        Base.__init__(self)
        print("Calling private member of base class:")
        print(self.a)
        print(self.__c)
obj1=Derived()
print(obj1.a)
print(obj1.__C)
obj2=Base()
print(obj2.a)   #Accessible
print(obj2.__c)
                       




# #How to protect functionality of the class
class Rbi:
    #Declaring public method
    def publicPolicy(self):
        print("check the public policy of RBI")
    #Declaring private method
    def __privatePolicy(self):
        print("There is some private policy which are not accessible for public")

class Sbi(Rbi):
    def __init__(self):  #first sbi class const called
        Rbi.__init__(self)#second parent class const called

    def callingPublicMethod(self):#child class public method
        print("\nInside child class")
        self.publicPolicy()#calling parent class public method

    def callingPrivateMethod(self):#child class public method
        self.__privatePolicy()#callng private class private method 

obj1=Sbi()
 obj1.callingPublicMethod()
 obj1.callingPrivateMethod()
 obj1.publicPolicy()
 obj1.__privatePolicy()
 obj2=Rbi()
 obj2.publicPolicy()
 obj2.__privatePolicy()
 obj2.publicPolicy()
 obj2.__Rbi__privatePolicy()




#WIPRO Question
n = int(input("Enter size of list: "))
list = []

for i in range(n):
    val = int(input("Enter element: "))
    list.append(val)


odd_list=[]
even_list=[]
for i in list:
    if i % 2 == 0:
        even_list.append(i)
    else:
        odd_list.append(i)  

print("result:",even_list+odd_list) 



#Stack implementation without size limit
import sys
class Stack:
    def __init__(self):
        self.stacklist=[]#stack initialize
    
    def push(self,value):
        self.stacklist.append(value)

    def displayStack(self):
        print("----------------------------------------------------")
        print(self.stacklist) 
        print("----------------------------------------------------")   

    def isEmpty(self):
        if self.stacklist==[]:
            return True
        else:
            return False

    def pop(self):
        if self.isEmpty():
            print("Stack is empty") 
        else:
            return self.stacklist.pop()  

    def deleteStack(self):
        self.stacklist=None
        return "Stack is deleted"        
    
    def peek(self):
        if self.isEmpty():
            return "Stack is Empty"
        else:
            return self.stacklist[-1]


stackobj=Stack()
while True:
    print("1.Push Element in stack: ")
    print("2.Display Stackelement")
    print("3.check Is Empty")
    print("4.Pop element")
    print("5.Delete Stack")
    print("6.Peek")
    print("7.Exit")
    choice=int(input("Enter your choice:"))
    if choice == 1:
        val=int(input("Enter the value for stack:"))
        stackobj.push(val)
    elif choice==2:
        stackobj.displayStack()
    elif choice==3:
        print(stackobj.isEmpty())
    elif choice==4:
        print(stackobj.pop())
    elif choice==5:
        print(stackobj.deleteStack())
    elif choice==6:
        print(stackobj.peek())                      
    elif choice==7:
        sys.exit()


#Stack implementation with size limit
import sys

class Stack:
    def __init__(self,stacksize):
        self.stackList =[]                 #stack created
        self.stacksize =  stacksize 

    def isFull(self):
        if len(self.stackList) == self.stacksize :
            return True
        else:
            return False                  
    
    
    def push(self, val):
        if self.isFull():
            print("stack is full ")    
        else:
            self.stackList.append(val)



    def displayStack(self):
        print("============================")
        print(self.stackList)
        print("============================")
            
    def isEmpty(self):
        if self.stackList == []:
            return True
        else:
            return False
        
    def pop(self):
        if self.isEmpty():
            print("Stack is empty..")

        else:
            return self.stackList.pop()    
        

    def deleteStack(self):
        self.stackList = None
        return "Stack is deleted"
    
    def peekElement(self):
        if self.isEmpty():
            print("Stack is empty. ")
        else:
            return self.stackList[-1]

size = int(input("enter the size of the stack : ")) 
stackObj = Stack(size)       




while True:
    
    print("1.Push element: ")
    print("2. Display stack elements: ")
    print("3. IS empty? ")
    print("4. Pop the element")
    print("5. Delete the stack ")
    print("6. Peek Element ")
    print("7. Exit. ")


    choice = int(input("enter your choice: "))
    if choice == 1:
        val = int(input("enter the value for stack: "))
        stackObj.push(val)


    elif choice == 2:
        stackObj.displayStack()

    elif choice == 3:
        print(stackObj.isEmpty())

    elif choice == 4:
        print(stackObj.pop())

    elif choice == 5:
        print(stackObj.deleteStack())  

    elif choice == 6:
        print(stackObj.peekElement())      

    elif choice == 7:
        sys.exit()







#Tower of Hanoi
import time

# Initial rods
A = [3, 2, 1]
B = []
C = []

def display(step):
    print(f"A= {A}    B= {B}    C= {C}")
    print(f"Pass {step} Completed--------------------")
    time.sleep(2)


print("Initial State:")
display(0)

# Step 1
C.append(A.pop())
display(1)

# Step 2
B.append(A.pop())
display(2)

# Step 3
B.append(C.pop())
display(3)

# Step 4
C.append(A.pop())
display(4)

# Step 5
A.append(B.pop())
display(5)

# Step 6
C.append(B.pop())
display(6)

# Step 7
C.append(A.pop())
display(7)

print("Final State:")
display("Done")















































































































    






               




       