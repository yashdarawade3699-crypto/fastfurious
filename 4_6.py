import pandas as pd
df = pd.read_csv("employee.csv")
import matplotlib.pyplot as plt
print(df[["Name", "Department", "Salary"]])
avg = df.groupby("Department")["Salary"].mean()
print(avg)
print(df.loc[df["Salary"].idxmax()])
avg.plot(kind="bar", title="Average Salary")
plt.show()
plt.figure()
plt.hist(df["Salary"], bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.show()
