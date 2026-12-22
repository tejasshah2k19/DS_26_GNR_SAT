#sort and rank 
#asc dsc sort 
#rank 


#sort -> single colm or multi colum -> sort_values()
#index -> sort_index()
#top 5 , bottom 
#nlargest() nsmallest()


import pandas as pd

data = {
    "RollNo": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Rahul", "Priya", "Amit", "Neha", "Raj", "Kiran", "Meena", "Jay"],
    "Course": ["Python", "Java", "Python", "Java", "PHP", "Python", "PHP", "Java"],
    "Age": [21, 22, 20, 23, 21, 24, 22, 20],
    "Marks": [95, 90, 65, 95, 72, 55, 88, 40],
    "City": ["Ahmedabad", "Surat", "Rajkot", "Ahmedabad", "Surat", "Rajkot", "Ahmedabad", "Vadodara"]
}

df = pd.DataFrame(data)
# print(df)


#sort_values() -> sort by column(s)

# sort_by_marks = df.sort_values(by="Marks")
# print(df) #original as it is 
# print(sort_by_marks) 

# sort_by_marks = df.sort_values(by="Marks",ascending=False)
# print(sort_by_marks)


#Course DESC   Marks DESC 
# sort_by_marks = df.sort_values(by=["Course","Marks"],ascending=False)
# print(sort_by_marks)

#Course DEC Marks ASC 
# sort_by_marks = df.sort_values(by=["Course","Marks"],ascending=[False,True])
# print(sort_by_marks)

#modify original data frame 
# df.sort_values(by="Marks",inplace=True)
# print(df)


data2 = {
    "Name":["Rahul","Sam","Rock","Jack","Amber"],
    "Marks":[85,90,95,90,70]
}

#sort_index() -> sort index -default row -> default index ->asc 
#sort_index(axis=1) => sort column name -> asc 
# df1 = pd.DataFrame(data2)
# print(df1)
# print(df1.sort_index(ascending=False))
# print(df1.sort_index(axis=1))


# sort_values vs sort_index 
# data              index labels
# by                axis 
# one or more col   either row or column 


 

# data2 = {
#     "Name":["Rahul","Sam","Rock","Jack","Amber"],
#     "Marks":[85,None,95,90,None]
# }


# df2 = pd.DataFrame(data2)

# print(df2.sort_values(by="Marks"))
# print(df2.sort_values(by="Marks",ascending=False))


# print(df2.sort_values(by="Marks",na_position="first"))
# print(df2.sort_values(by="Marks",ascending=False,na_position="first"))



#result --> top 3 students 
#result --> bottom 3 students 
# df = pd.DataFrame(data)
# print(df)

# print("Top 3 students ")
# print(df.nlargest(3,"Marks"))
# print("Bottom 3 students ")
# print(df.nsmallest(3,"Marks"))



# print("Top 3 students ")
# print(df.nlargest(3,["Marks","Age"]))
# print("Bottom 3 students ")
# print(df.nsmallest(3,["Marks","Age"]))


##########################Rank#####################################
#rank()

#                 4.5 3  1  6  4.5 2  7       
marks = pd.Series([85,92,95,70,85, 93,60])

#95 1 
#93 2
#92 3
#85 4.5 |  4,5  {4+5/2=>4.5}  
#70 6
#60 7

# print(marks.rank())
print("Average")
print(marks.rank(ascending=False))

#tie ->rank -> average 
#min, max, first,dense 


 
# print(marks.rank())
# print("Min")
# print(marks.rank(ascending=False,method="min"))

# print("Max")
# print(marks.rank(ascending=False,method="max"))

# print("First")
# print(marks.rank(ascending=False,method="first"))

# print("Dense")
# print(marks.rank(ascending=False,method="dense"))



print(marks.rank(ascending=False,pct=True))


