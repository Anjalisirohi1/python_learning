import pandas as pd
import numpy as np
#SERIES

# s = pd.Series([10,20,30,40,50])
# print(s)
# s.name = "calories"
# print(s)
#
# #INDEXING
#
# print(s[2:4])
#
# #iloc -> location based indexing
# # print(s.iloc[3])
# # print(s.iloc[[3,4,5]])
#
# index = ["apple","banana","grapes","orange","strawberry"]
# s.index = index
# print(s)
#
# print(s["grapes"])
# #loc -> label based indexing(start and end both are  included)
# print(s.loc["grapes"])
#
# print(s.loc["banana":"orange"])


fruit_protein = {
    "Avocado": 2.0,       # grams of protein
    "Guava": 2.6,
    "Blackberries": 2.0,
    "Oranges": 0.9,
    "Banana": 1.1,
    "Apples": 0.3,
    "Kiwi": 1.1,
    "Pomegranate": 1.7,
    "Mango": 0.8,
    "Cherries": 1.0
}
s2 = pd.Series(fruit_protein)
print(s2)
s2.name = "Protein"
print(s2)

#CONDITIONAL SELECTIONAL
print(s2[s2>1])

#LOGICAL OPERATORS-and,or,not

print(s2[(s2>0.5) | (s2<=2)])
print(s2[~(s2>1)])

#MODIFYING THE SERIES
s2["Mango"] = 2.8
print(s2)

ser = pd.Series(['a', np.nan, 1, np.nan, 2])
print(ser.notnull().sum())

#DATAFRAME
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", "Alice"],
    "Age": [25, 30, 35, np.nan, 29, 25],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "HR"],
    "Salary": [50000, 60000, 70000, 62000, np.nan, 50000]
}
print(data)

df = pd.DataFrame(data)
print(df)
print(df.head(2))
print(df.tail(2))

#iloc and loc
print(df.iloc[1:3,:2])#rows,column
print(df.loc[1:2,["Age","Department"]])
print(df[["Age","Department"]])

#DROP
# print(df.drop("Age",axis = 1,inplace = True))#by default inplace if false that's why there are no changes in original df
print(df)
print(df.shape)
print(df.dtypes)
print(df.info())
print(df.describe())

#BROADCASTING

print(df["Salary"])
df["Salary"] += 5000
print(df['Salary'])

#RENAMING COLUMNS

df.rename(columns= {"Department":"Dept"},inplace = True)
print(df)
print(df["Dept"].unique())
print(df["Dept"].value_counts())

df["Promoted Salary"] = df["Salary"] * 10
print(df)

#DATA CLEANING

#get rid of all null values
print(df.isnull().sum())
print(df.dropna(how = "any"))#any row that had any null value is droped
print(df.dropna(how = "all"))#if all the values in any row are null then we drop the row

#fill the null values
print(df.fillna(0))
print(df["Age"].fillna(df["Age"].mean()))
print(df["Salary"].fillna(df["Salary"].median()))

#forwardfill
print(df["Age"].fillna(df["Age"].ffill()))
print(df["Age"].fillna(df["Age"].bfill()))

print(df["Name"].replace("Charlie","Rose"))

#to change in original

df["Name"] = df["Name"].replace("Charlie","Rose")
print(df)

#DEALING WITH DUPLICATE VALUES
df_dup = df[df.duplicated(keep = "first")]
print(df_dup)
df = df.drop_duplicates()
print(df)

#INVALID VALUES
#lambda
df["Promoted Salary"] = df["Promoted Salary"].apply(lambda x: x/10 if x > 650000 else x)
print(df)

# df["Name"] = "alice_fernandes"
# df[["first name","last name"]] = df["Name"].str.split("_")

#apply and lambda
def multiply_age(x):
    return x*2

df["Age"] = df["Age"].apply(multiply_age)
print(df)

df["Age"] = df["Age"].apply(lambda x: x/2)
print(df)

#JOINS & MERGES
department_info = {
    "Dept": ["HR", "IT", "Finance"],
    "Location": ["New York", "San Francisco", "Chicago"],
    "Manager": ["Laura", "Steve", "Nina"]
}
df2 = pd.DataFrame(department_info)
print(df2)

#concat
print(pd.concat([df,df2]))#row wise

print(pd.concat([df,df2],axis = 1))

print(pd.merge(df,df2,on ="Dept"))

#IMPORT FILE
# data = pd.read_csv("pass the path")
#in google notebook just upload that csv
#data = pd.read_csv("data.csv")
#data.head() ->first 5 rows