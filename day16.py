# import pandas as pd
# d = {
#     "name":["vishal","virat","vineet"], # 3 rows
#     "salary":[100,200,300] # 3 rows
# }
# df = pd.DataFrame(data=d)
# # add column
# # df["marks"] = [10,20,30]
# # df["marks"] = df["salary"] / 2
# # print(df)

# df["Holidays"] = df["salary"] / 100
# df["decrement"] = [10,20,30]
# # df.drop(["salary","name"]),axis=1,inplace=True
# print(df)

import pandas as pd
data = {
    "Emp_Id":[101,102,103,104,105,106],
    "Name":["Amit","Riya","raj","Sara","john","Neha"],
    "Department":["IT","HR","Finance","IT","Sales","HR"],
    "Salary":[50000,45000,60000,55000,48000,52000],
    "Experience":[2,3,5,4,1,3]
}
df = pd.DataFrame(data)
# print(df.loc[2,"Name"])
# print(df.iloc[2,0])
# print(df)

# Get row 
# print(df.iloc[2])

# # Get multi rows using loc
# print(df.loc[0:3])

# # Get sub data usinf loc
# df1 = df.iloc[0:2,[0]]
# print(df1)
# df2 = df.loc[0:2, ["Name"]]
# print(df2)
# df.drop(columns=["Experience"],inplace=True)
# print(df3)

# print(df.loc[1])
# print(df.iloc[1])
# print(df)

import pandas as pd 
import numpy as np
url="https://raw.githubusercontent.com/Manan-7773/Student_data_manager/main/student-data.json"
# read json 
df=pd.read_json(url)
# print(df)
# print(df.iloc[3:9:5])

# Filter
df1 = df[df["english"] == 95]
print(df1)

# filter2
print(df.loc[df["physics"] <= 56])