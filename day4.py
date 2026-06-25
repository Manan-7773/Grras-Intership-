# Funtion 

""""
 def hello():
    print("HEllo is Working")

hello()

def hello(a) : # as a parameter
    print(a)
hello(100) # as a Argument 


def add (a,b) :
    print(a+b)
add(10,5)
add()


def power(a = 2,b = 5): # Default argument
    print(a**b)
power(2,3)

def marks(a):
    for i in range(len(a)):
        print(a[i])
marks([10,20,30,40,50])

def student(a):
    print(a)
    print(a[0])

student([1,2,3,4,5,6])

def address(a):
    for word in a:
        for ch in word:
            print(ch)

address(["hello", "Manan"])


# Lambda Function
star=lambda *x:x
print(star(10,20,30,40,50))
    
"""


# print(i for i in range(10))

# l = [10,20,30,40,50,60]
# print ([l[i] for i in range(len(l))])


# l= [10,20,[30,40,50,60]]
# print(l[2])

# l=[10,20,[30,40,50,60]]
# print([l[2][i] for i in range(len(l[2]))])


# list

# l = [10,20,30,40,50]
# print(l[0])
# print(len(l))
# l.append(60)
# print(l)
# l.insert(2,25)
# print(l)

# Example of append 

# l = ["Hello","Your name ","Python"]
# l.append("Arya Main")
# print(l)
# print(l[0])
# print(l[-1])

# Exmple of inserting 
# l = ["True,","False",10,20]
# l.insert(1,100)
# print(l)


# l = [10,20,30,{"name": "Manan","address": ["jaipur","Kukas","hometown","friend house"]}]
# print(l[3] ["address"])
# print(l[-1]["address"])


# Dictionary
# d = {"name": "Hello","age": 20}
# print(d.keys())
# print(d.values())
# for i in d.keys():
#     print(i)    
#     print(d[i])


data = {
  "Message": "Number of Post office(s) found: 6",
  "Status": "Success",
  "PostOffice": [
    {
      "Name": "Achrol",
      "Description": "",
      "BranchType": "Sub Post Office",
      "DeliveryStatus": "Delivery",
      "Taluk": "Jaipur",
      "Circle": "Jaipur",
      "District": "Jaipur",
      "Division": "Jaipur Moffusil",
      "Region": "Jaipur HQ",
      "State": "Rajasthan",
      "Country": "India"
    },
    {
      "Name": "Jaitpura Khinchi",
      "Description": "",
      "BranchType": "Branch Post Office",
      "DeliveryStatus": "Delivery",
      "Taluk": "Jaipur",
      "Circle": "Jaipur",
      "District": "Jaipur",
      "Division": "Jaipur Moffusil",
      "Region": "Jaipur HQ",
      "State": "Rajasthan",
      "Country": "India"
    },
    {
      "Name": "Kali Pahadi",
      "Description": "",
      "BranchType": "Branch Post Office",
      "DeliveryStatus": "Delivery",
      "Taluk": "Jaipur",
      "Circle": "Jaipur",
      "District": "Jaipur",
      "Division": "Jaipur Moffusil",
      "Region": "Jaipur HQ",
      "State": "Rajasthan",
      "Country": "India"
    },
    {
      "Name": "Kant",
      "Description": "",
      "BranchType": "Branch Post Office",
      "DeliveryStatus": "Delivery",
      "Taluk": "Jaipur",
      "Circle": "Jaipur",
      "District": "Jaipur",
      "Division": "Jaipur Moffusil",
      "Region": "Jaipur HQ",
      "State": "Rajasthan",
      "Country": "India"
    },
    {
      "Name": "Labana",
      "Description": "",
      "BranchType": "Branch Post Office",
      "DeliveryStatus": "Delivery",
      "Taluk": "Jaipur",
      "Circle": "Jaipur",
      "District": "Jaipur",
      "Division": "Jaipur Moffusil",
      "Region": "Jaipur HQ",
      "State": "Rajasthan",
      "Country": "India"
    },
    {
      "Name": "Rajpurawas Tala",
      "Description": "",
      "BranchType": "Branch Post Office",
      "DeliveryStatus": "Delivery",
      "Taluk": "Jaipur",
      "Circle": "Jaipur",
      "District": "Jaipur",
      "Division": "Jaipur Moffusil",
      "Region": "Jaipur HQ",
      "State": "Rajasthan",
      "Country": "India"
    }
  ]
}
# for i in data["PostOffice"]:
#     print(i["Name"], i["Description"],"BranchType", i["BranchType"], "DeliveryStatus", i["DeliveryStatus"], "Taluk", i["Taluk"], "Circle", i["Circle"], "District", i["District"], "Division", i["Division"], "Region", i["Region"], "State", i["State"], "Country", i["Country"])   
#     print("\n")

# print(data["Message"])
# print(data["Status"])
# for i in range(len(data["PostOffice"])):
#     print(data["PostOffice"][i])
#     print("\n")
 
