import pandas as pd

data = {
    "RollNo": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Rahul", "Priya", "Amit", "Neha", "Raj", "Kiran", "Meena", "Jay"],
    "Course": ["Python", "Java", "Python", "Java", "PHP", "Python", "PHP", "Java"],
    "Age": [21, 22, 20, 23, 21, 24, 22, 20],
    "Marks": [85, 90, 65, 95, 72, 55, 88, 40],
    "City": ["Ahmedabad", "Surat", "Rajkot", "Ahmedabad", "Surat", "Rajkot", "Ahmedabad", "Vadodara"]
}
df = pd.DataFrame(data)
print(df)


print(df["Marks"])

print(df["Marks"] > 80) #boolean >80 Ture , False 


print(df[ df["Marks"] > 80 ])


print(df[ (df["Marks"] > 80) & (df["Age"] >= 22) ])

print( (df["City"] == 'Ahmedabad') | (df["City"] == "Surat") )

#isin

print(df["City"].isin(["Ahmedabad","Surat"]))


print(df[df["City"].isin(["Ahmedabad","Surat"])])


#>=80  <=90

print((df["Marks"]>=80)&(df["Marks"] <= 90)) 

print(df[   (df["Marks"]>=80)&(df["Marks"] <= 90) ]) 

print(df[ df["Marks"].between(80,90) ])


print(df.query("Marks >= 80 and Marks <= 90"))


print(df.query("Marks >= 80 and Age >= 22"))

testMarks = 50
print(df.query("Marks >= @testMarks"))


print(df["Marks"].where(df["Marks"] >= 70))

print(df["Marks"].where(df["Marks"] >= 70,other="Fail"))


print("*"*30)
#where 
print(df["Marks"].where(df["Marks"] >= 70))
#mask
print(df["Marks"].mask(df["Marks"] >= 70))
