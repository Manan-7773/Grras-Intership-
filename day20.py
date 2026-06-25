# import matplotlib.pyplot as plt
# import numpy as np
 
# x = np.arange(4)
 
# y1 = [1, 1.2, 2.3, 1.2]
# y2 = [1.5, 1.4, 1, 3.2]
# y3 = [4, 3, 2, 1]
 
# w = 0.25
 
# plt.bar(x - w, y1, width=w, label="2023", color="lightblue")
# plt.bar(x,     y2, width=w, label="2024", color="blue")
# plt.bar(x + w, y3, width=w, label="2025", color="lightgreen")
 
# plt.xticks(x, ["Vehicle", "Home", "Work", "Office"])
# plt.yticks([0, 1, 2, 3, 4], ["0", "1M", "2M", "3M", "4M"])
 
# plt.title("Sales Comparison by Category")
# plt.xlabel("Category")
# plt.ylabel("Sales (Millions)")
 
# plt.grid(axis="y")
# plt.legend()
# plt.show()

# # pie chart
# import matplotlib.pyplot as plt

# fruits = ['apple','banana','orange','watermelon']
# count = [40,30,15,70]
# plt.pie(count, labels=fruits)
# plt.show()

import matplotlib.pyplot as plt
 
# subplot
# first chart
x = [1,2,3,4,5]
y = [10,20,30,40,55]
 
plt.subplot(1,2,1) # row,cols,position
plt.plot(x,y)
plt.xlabel("x axis")
plt.ylabel("y axis")
 
# second chart
x1 = ['apple','banana','orange','watermelon']
y1 = [40,30,15,70]
 
plt.subplot(1,2,2) # row,cols, position
plt.pie(y1,labels=x1,startangle=90)
plt.xlabel("x1 axis")
plt.ylabel("y1 axis")
plt.tight_layout()
plt.show()