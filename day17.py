import pandas as pd 
import numpy as np
url="https://raw.githubusercontent.com/Manan-7773/Student_data_manager/main/student-data.json"
# read json 
df=pd.read_json(url)

# Ascending
# a = df.sort_values("english")
# print(a)

# Descending
# b = df.sort_values("english",ascending=False)
# print(b)

# If i want to make it permanent so inplace i will use 

# Method 2 for aescending
# c = df.sort_values(by=["english"],)
# print(c)

# # Multiple coulumns sorting 
# df.sort_values(by = ["english","maths"],ascending=[False,True])

# d = df.sort_values("name")
# print(d)
# d = df["name"] = df["name"].str.lower()
# print(d)

# Add column total
# a = df["total"] = df["english"]+df["maths"]+df["physics"]
# print(a)

# # Add Row
# d = df.loc[14] = ["Manan","male",50,80,30,160]
# print(d)
# print(df)

# df.drop 

df.drop([6,7,8,9,10,11,12,13,],inplace=True)
df
df['doj'] = ['2025-01-01','2025-02-02','2025-03-03','2025-04-04','2025-05-05','2025-06-06']
# a = df['doj'].dtype
# print(a)
# print(df)

# covert stirng to date 
df['doj'] = pd.to_datetime(df['doj'])
a = df['doj'].dtype
print(a)

# Date operation
# b = df['doj'].dt.year
# c = df['doj'].dt.month
# d = df['doj'].dt.day
# e = df['doj'].dt.day_name()
# print(a)
# print(b)
# print(c)
# print(d)
# print(e)



# # 20 days 
# df['doj'] + pd.to_timedelta("20 days")
# print(df)