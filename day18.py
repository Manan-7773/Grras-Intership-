# import pandas as pd
# url = "https://raw.githubusercontent.com/rajendra0968jangid/Ds-Arya/main/file2.json"
# df = pd.read_json(url)
# df.loc[4,"marks"] = None
# df.loc[3,"roll no"] = None
# a = df.isnull()

# # Column count missing value
# b = df.isnull().sum()

# # print(a)
# # print(b)
# print(df)

# import pandas as pd
# url = "https://raw.githubusercontent.com/rajendra0968jangid/Ds-Arya/main/file2.json"
# df = pd.read_json(url)
# df1 = pd.read_json(url)
# df.isnull()
# print( null value by row
# df.dropna()
# # drop null value by column
# df.dropndf)
# dropa(axis=1)
# Fill by zero
# a = df.fillna(0)
# print(a)

# b = print(df.fillna({"roll no":200,"marks":100}))
# print(b)
# # 
# df["roll_no"] = df["roll_no"].fillna(200)
# df["marks"] = df["marks"].fillna(100)
# print(df)
 
# print(df.fillna({"marks":df["marks"].mean()}))

# Manually
# df["marks"].sum()
# df["marks"].avg()
# df["marks"].min()
# df["marks"].max()

# # Aggregation
# df["marks"].agg(["sum","min","max","avg"])

# Concatenate
import pandas as pd
 
url = "https://raw.githubusercontent.com/rajendra0968jangid/Ds-Arya/main/file2.json"
df = pd.read_json(url)
 
df1 = pd.read_json(url)
#pd= pd.concat([df,df1]) #row
df1.loc[2,'name'] ='Manan'
pd =pd.concat([df,df1],axis=1)
 
print(pd)
 
