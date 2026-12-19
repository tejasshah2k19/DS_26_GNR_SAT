import pandas as pd 


data = {
    "Name": ["Amit", "Neha", "Raj", "Priya", "Karan",
             "Meera", "Jay", "Riya", "Dev", "Anu"],
    "Age": [22, 25, 21, 24, 26, 23, 22, 27, 25, 24],
    "City": [pd.NA, "Surat", "Rajkot", "Ahmedabad",
             "Vadodara", "Surat", "Rajkot", "Ahmedabad",
             "Surat", "Vadodara"],
    "Salary": [30000, 45000, 28000, 50000, 55000,
               38000, 32000, 60000, 48000, 42000],
    "Marks": [85, 92, 76, 95, 88, 81, 79, 98, 90, 85],
    "Experience": [1, 3, 0, 4, 5, 2, 1, 6, 3, 2]
}


df = pd.DataFrame(data)

print(df)


#sort by marks 
sort_marks = df.sort_values(by="Marks")
print(sort_marks)

sort_marks = df.sort_values(by="Marks",ascending=False)
print(sort_marks)


sort_city_name = df.sort_values(by=["City","Name"])
print(sort_city_name)


sort_city_name = df.sort_values(by=["City","Name"],ascending=[False,True],na_position="first")
print(sort_city_name)

df = pd.DataFrame(data,index=[10,8,5,4,3,1,2,6,7,9])
print(df)
print(df.sort_index())
print(df.sort_index(axis=1))


print(df.nlargest(3,"Marks"))
print(df.nsmallest(3,"Marks"))

print("==========================================")
print(df.sort_values(by="Marks"))

print(df["Marks"].rank(ascending=False))


df["RankAvg"] = df["Marks"].rank(ascending=False,method="average")
print(df.sort_values(by="RankAvg"))


df["RankMin"] = df["Marks"].rank(ascending=False,method="min")
print(df.sort_values(by="RankMin"))


df["RankMax"] = df["Marks"].rank(ascending=False,method="max")
print(df.sort_values(by="RankMax"))

df["RankDense"] = df["Marks"].rank(ascending=False,method="dense")
print(df.sort_values(by="RankDense"))

df["RankFirst"] = df["Marks"].rank(ascending=False,method="first")
print(df.sort_values(by="RankFirst"))
