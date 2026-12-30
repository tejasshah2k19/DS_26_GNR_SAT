import pandas as pd
import numpy as np

weather = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "Temperature": [20, np.nan, 24, np.nan, 28],
    "Rain": [0, None, 2, 4, None],
    "Station": ["A", "A", "A", "B", "B"]
})


# print(weather)


# print(weather.isna())

# # print(weather[weather.isna()])

# print(weather.isna().sum())

# print(weather.isna().sum().sum())


# print(weather.isna())
# print(weather.isna().any(axis=1))

# print(weather.notna())

#drop
# print(weather)
# print(weather.dropna()) #how=any
# print(weather.dropna(how="all")) #
#particular col? 
# print(weather.dropna(subset=["Temperature"]))
# print(weather.dropna(thresh=3)) #min col 
# weather.dropna() # create new df with drop 
# weather.dropna(inplace=True) # modify same df 


#fill
#0
#q1 q2 q3* q4 : avg 
#50 55 60 55 X 60
 
# print(weather)
# print(weather.fillna(0))
# print(weather.fillna({"Temperature":weather["Temperature"].median(),
#                       "Rain":44,
#                       "Station":"Missing"
#                       }
#                      )
#       )


#ffill
#bfill
#interpolate

# print(weather)
# print(weather.ffill())
# print(weather.bfill())

# print(weather.ffill(limit=1))


print(weather)
print(weather.interpolate())


