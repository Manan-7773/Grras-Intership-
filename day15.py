# import pandas as pd 
# import numpy as np
# url="https://raw.githubusercontent.com/Manan-7773/Student_data_manager/main/file2.json"
# # read json 
# df=pd.read_json(url)
# print(df)

# # Head
# print(df.head(2))
# print(df.head(-2)) #it will print upper 3 rows , it will escape last values 
# print(df.head(-1)) #it will print upper 4 rows

# # Tail
# print(df .tail(2))
# print(df.tail(-1)) #it will escape staring value 0 
# print(df.tail(-4)) #it will escape staring value 4 

# Rename 
# df.rename(columns = {"name":"student_name"},inplace = True )
# print (df)

# # Shape
# print (df.shape)

# Info
# df["Salary"]=[100,200,300,np.nan,500]
# print (df.info())
# print (df.info(verbose=False))

# Describe
# df.describe(marks)


# import pandas as pd
# data = {
#     "Emp_Id":[101,102,103,104,105,106],
#     "Name":["Amit","Riya","raj","Sara","john","Neha"],
#     "Department":["IT","HR","Finance","IT","Sales","HR"],
#     "Salary":[50000,45000,60000,55000,48000,52000],
#     "Experience":[2,3,5,4,1,3]
# }
# df = pd.DataFrame(data)
# print(df)
# print("\n Head")
# print(df.head())
# print("\n Tail")
# print(df.tail())
# print("\n Info")
# print(df.info)
# print("\n Describe")
# print(df.describe())
# print("\n Rename")
# df.rename(columns={"Name":"Emp_Name"},inplace=True)
# print(df)

# Get single column data 
# df["name"]
# print(df)

# # Add single column data
# df["salary"] = df["marks"] + 100
# print(df)

# import pandas as pd
# d = {
#     "name":["vishal","virat","vineet"], # 3 rows
#     "salary":[100,200,300] # 3 rows
# }
# df = pd.DataFrame(data=d)
# # add column
# # df["marks"] = [10,20,30]
# df["marks"] = df["salary"] / 2
# print(df)

