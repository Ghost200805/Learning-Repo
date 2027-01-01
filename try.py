# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns

# # Load the data
# df = sns.load_dataset("mpg")
# print(df.head())

# # Q1. Convert horsepower into a NumPy array and find the maximum, minimum and mean.
# hp = df["horsepower"].to_numpy()
# print(np.nanmax(hp), np.nanmin(hp), np.nanmean(hp).round(2))   # nan functions skip missing values

# # Q2. Remove duplicate rows and fill missing horsepower with the median of its origin.
# df = df.drop_duplicates()
# print(df.isnull().sum())
# origin_median = df.groupby("origin")["horsepower"].transform("median")
# df["horsepower"] = df["horsepower"].fillna(origin_median)
# print(df["horsepower"].isnull().sum())

# # Q3. Mark cars with mpg 25 or more as High efficiency, others as Low.
# #     Count each type.
# df["efficiency"] = np.where(df["mpg"] >= 25, "High", "Low")
# print(df["efficiency"].value_counts())

# # Q4. Display the top 3 cars by mpg and the origin with the highest average mpg.
# print(df.sort_values("mpg", ascending=False).head(3)[["name", "mpg", "origin"]])
# avg = df.groupby("origin")["mpg"].mean()
# print(avg.round(2))
# print("Highest:", avg.idxmax())

# # Q5. Pie chart of the number of cars from each origin.
# count = df["origin"].value_counts()
# plt.pie(count.values, labels=count.index, autopct="%1.1f%%")
# plt.title("Cars by Origin")
# plt.show()







import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

crashes = sns.load_dataset("car_crashes")
print(crashes.head())

# Q1. Create a NumPy array of total crashes. (2 M)
total = crashes["total"].to_numpy()
print(total)

# Q2. Create a Series of alcohol-related crashes and show the first 10. (5 M)
alcohol = pd.Series(crashes["alcohol"])
print(alcohol.head(10))

# Q3. Check missing values and fill not_distracted with its mean. (5 M)
print(crashes.isnull().sum())
mean_value = crashes["not_distracted"].mean()
crashes["not_distracted"] = crashes["not_distracted"].fillna(mean_value)
print(crashes["not_distracted"].head())

# Q4. Show all rows where speeding is greater than its median. (5 M)
median_speeding = crashes["speeding"].median()
result = crashes[crashes["speeding"] > median_speeding]
print(result)

# Q5. Draw a scatter plot of alcohol vs speeding. (8 M)
plt.figure(figsize=(8, 6))
plt.scatter(crashes["alcohol"], crashes["speeding"], color=["green"])
plt.title("Alcohol vs Speeding")
plt.xlabel("Alcohol")
plt.ylabel("Speeding")
plt.grid(True)
plt.show()