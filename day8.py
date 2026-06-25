# class address:
#     city="jaipur"
#     state="rajasthan"
# a = address()
# print(a.city)
# print(a.state)

# class address:
#     def __init__(self,city,state):
#         self.city=city
#         self.state=state
# a = address("jaipur","rajasthan")
# print(a.city)
# print(a.state)

# class address:
#     def __init__(self,city,state):
#         self.city=city
#         self.state=state
#     def show(self): #Method to show the details of the address
#         print("City is ",self.city)
#         print("State is ",self.state)
# a = address("jaipur","rajasthan")  #object of the class address
# a.show()
    
# Inheritance

"""class Address:
  def __init__(self,city,state):
    self.city = city
    self.state = state
  
  def location(self):
    return f"my location is {self.city} in {self.state}"
 
class User(Address):
  def __init__(self,name,age,city,state):
        super().__init__(city,state)
        self.name = name
        self.age = age
    # self.city = city
    # self.state = state
 
  def userName(self):
    print(f"my name is {self.name}")
 
  def userDetails(self):
    print(f"my name is {self.name} and my location is {self.city} in {self.state}")
 
u = User("rajendra",20,"kukas","rajasthan")
u.userDetails()
u.location()
print(u.city)
 
# a = Address("kukas","rajasthan")
"""

# Encapsulation

"""class address:
    def __init__(self,city,state):
        self.__city=city  #if we use __ before the variable name then it becomes private variable and we can not access it outside the class
        self.state=state
    
    def location(self):
        return f"my location is {self.__city} in {self.state}"
    
    def getcity(self):
        return self.__city

a = address("Jaipur","Rajasthan")
a.location()
# print(a.city)
print(a.getcity())
print(a.state)
"""

# Polymorpism

"""class address:
    def __init__(self,city,state):
        self.city=city
        self.state=state

    def location(self):
        print(f"my location is {self.city} in {self.state}")

class hometown:
    def __init__(self,city,state):
         self.city=city
         self.state=state

    def location(self):
        print(f"my hometown is {self.city} in {self.state}")

a = address("Jaipur","Rajasthan")
a.location()

b = hometown("Kukas","Rajasthan")
b.location()"""

# Class Variables
"""
class Withdraw:
  total = 0 # class variable
  def __init__(self,city,state):
    self.city = city
    self.state = state
    Withdraw.total += 1
 
  def location(self):
    print("location")
 
a = Withdraw("jaipur","rajasthan")
 
b = Withdraw("bhilwara","rajasthan")
 
a.total
print(a.total)
print(b.total)
"""


# Overiding
""""
class Address:
    def __init__(self,city,state):
        self.city=city
        self.state=state

    def location(self):
        print("Address location")

class user(Address):
    def __init__(self,name,age,city,state):
        super().__init__(city,state)
        self.name=name
        self.age=age

    def location(self): #overing the location method of the parent class
        print("User location")
              
u = user("Manan",20,"Kukas","Rajasthan")
u.location()
"""
# tuple - immutable (Not changeable
# list - mutable (changeable)
l = (1,2,3,4,5)
print(l)
