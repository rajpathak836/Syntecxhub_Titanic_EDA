
import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

# Load dataset
df = pd.read_csv("titanic.csv")

print("Dataset Preview:")
print(df.head())
print("\nData Info:")
print(df.info())

# Plot 1
plt.figure()
df.groupby("sex")["survived"].mean().plot(kind="bar")
plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")
plt.tight_layout()
plt.savefig("survival_by_gender.png")
plt.show()

# Plot 2
plt.figure()
df.groupby("pclass")["survived"].mean().plot(kind="bar")
plt.title("Survival Rate by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.tight_layout()
plt.savefig("survival_by_class.png")
plt.show()

print("\nGraphs displayed and images saved successfully.")
