# OOP

# class Manan:
#     def __init__(self, name):
#         self .name=name
#     def show(self):
#         print(self .name)

# m = Manan("Hello")    
# m.show()


# class Manan:
#     def __init__(self):
#         print("Constructor is called")

#     def show(self):
#         print("Show method is called")  
# m = Manan()
# m.show()

# class manan:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def getage(self):
#         print("Age is ",self.age)

#     def getname(self):
#         print("Name is ",self.name)\
        
# m = manan("Manan",20)
# m.getage()
# m.getname()

# class student:
#     def __init__(self,*args):
#         print(type(args))
#         self.name=args[0]
#     def getstu(self):
#         # print("Student is ",self.name)
#         return self.name

# s = student("Manan")
# t=s.getstu()
# print (t)

# class college:
#     def __init__(self,name,location):
#         self.name=name
#         self.location=location
#     def getcol(self):
#         print("College name is ",self.name)
#         print("College location is ",self.location)

# c = college("Arya Mains", "Kukas")
# c.getcol()


class Student:
    def __init__(self,*args):
        self.data=args
    def users(self):
        for i in self.data[0]:
            print(i)
    def details(self):
        for i in self.data[1]:
            print(self.data[1][i])
s=Student(["Dheeraj","kunal","harsh","praveen"],{"address":"kukas","college":"arya","loc":"jaipur"})
s.users()
s.details()