import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("/content/data01.csv")

# 1) 
house_median = df["median_house_value"].median()
print("\n1) Median of median_house_value:", house_median)

# 2) 
x_rooms_median = df["total_rooms"].median()
low = df[df["total_rooms"] < 500].index

print("\n2) Before replacing:")
print(df.loc[low, "total_rooms"])

for i in low:
    df.loc[i, "total_rooms"] = x_rooms_median

print("After replacing")
print(df.loc[low, "total_rooms"])

# 3)
young = df[df["housing_median_age"] < 25]
print("\n3) Rows with housing_median_age less than 25:", len(young))
print(young.to_string())

# 4) 
print("\n")
plt.figure(figsize=(12, 7))
plt.scatter(df["median_income"], df["median_house_value"], alpha=0.4, s=15)
plt.xlabel("Median Income")
plt.ylabel("Median House Value")
plt.show()
