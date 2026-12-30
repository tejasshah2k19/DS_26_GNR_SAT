#duplicates 
#replace 

import pandas as pd

df = pd.DataFrame({
    "RollNo": [101, 102, 103, 101, 104, 102, 105, 106],
    "Name": ["Rahul", "Priya", "Amit", "Rahul", "Neha", "Priya", "Raj", "Kiran"],
    "Course": ["Python", "Java", "Python", "Python", "Java", "Java", "PHP", "Python"],
    "Marks": [85, 90, 78, 85, 95, 90, 72, 88],
    "City": ["Ahmedabad", "Surat", "Rajkot", "Ahmedabad", "Ahmedabad", "Surat", "Vadodara", "Rajkot"]
})
print(df)

#duplicated() -> boolean series , it will not remove duplicate data , 

print(df.duplicated())
print(df.duplicated().sum())
print(df.drop_duplicates())
print(df.drop_duplicates(keep="last"))
print(df.drop_duplicates(subset=["RollNo"]))


#unique 

print(df["Course"].unique())

print(df["Course"].nunique())

print(df.nunique())


print(df.value_counts())
print(df["Course"].value_counts())


#replace 

df["City"].replace("ahmedabad","AHD")
df["City"].replace({"ahmedabad":"AHD","surat":"SRT"})


#replace -> fillna? 
#fillna => missing values , replace => specified value 
#scalar  ,                   regex , colum mapping 


#regex 
#phone -> 
#name -> 

df = pd.DataFrame({
    "RollNo": [101, 102, 103, 101, 104, 102, 105, 106],
    "Name": ["Rahul", "Priya", "Amit", "Rahul", "Neha", "Priya", "Raj", "Kiran"],
    "Course": ["Python", "Java", "Python", "Python", "Java", "Java", "PHP", "Python"],
    "Marks": [85, 90, 78, 85, 95, 90, 72, 88],
    "City": ["Ahmedabad", "Surat", "Rajkot", "Ahmedabad", "Ahmedabad", "Surat", "Vadodara", "Rajkot"],
    "Phone":["98569-85475","95652 52624","8596524525","98569-85475","95652 52624","8596524525","98569-85475","95652 52624"]
})


df["Phone"] = df["Phone"].replace(r"[-]","",regex=True)

print(df)

df["Phone"] = df["Phone"].replace(r"\s","",regex=True)

print(df)