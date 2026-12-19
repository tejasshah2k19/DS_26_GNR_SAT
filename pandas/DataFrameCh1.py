import pandas as pd 


data = {
    "Name": ["Rahul", "Priya", "Amit"],
    "Age": [21, 22, 20],
    "Marks": [85, 90, 78]
}

# Name    Age     Marks 
# Rahul   21      85
# Priya   22      90
# Amit    20      78

student = pd.DataFrame(data)

print(student)  # we got data as tabular form , data frame , also every row will get index 
 
 
print(student.iloc[0]) 
print(student.loc[0])  # custom index 


              



student2 = pd.DataFrame(data,index=["s1","s2","s3"])
print(student2)

print(student2.iloc[0])
print(student2.loc["s1"])


print(student.columns)

#1000 records 

#top 7 record 
print(student.head(7))

#bottom 5 records 
print(student.tail(5))


#info 
print("$"*30)
print(student.info())

#describe
print("$"*30)
print(student.describe())


print("count =>",student.count())

print("nuniq =>",student.nunique())



data = {
    "Name":["Amit","Rahul","Priya","Neha","Rahul"],
    "Department":["IT","CS","IT","HR","CS"],
    "City":["Ahd","Ahd","GNR","HMT","Ahd"],
    "Salary":[35000,25000,45000,40000,25000],
    "Bonus":[35000,15000,25000,30000,15000]
}


df = pd.DataFrame(data)
print(df)


print(df.count())
print(df.nunique())

#particular col 
print(df["Department"])
print(df["Department"].nunique())


print("********************************")
print(df.nunique(axis=0))
print(df.nunique(axis=1))


print("********************************")
#add new column Area 
df["Area"] = "Navrangpura"
print(df)
df["TotalSalary"] = df["Salary"] + df["Bonus"]
print(df)
 

print("********************************")
#modify 
df["Bonus"] = df["Bonus"]  + 1000 
print(df)

df.loc[0,"Bonus"] = 50000 
print(df)

#conditional modification
print(df[df["Salary"] > 40000 ])
df.loc[ df["Salary"] > 40000 ,"Salary"] =  100000 
print(df)






print("********************************")
#remove 
city_remove_df = df.drop(columns=["City"])
print(df) 
print(city_remove_df)

df = df.drop(columns=["City"])
print(df) 

#rename 
print("********************************")
print(df)
df = df.rename(columns={
                        "Name":"Employee Name",
                        "Salary":"Payout"
                        }
               )
print(df)
