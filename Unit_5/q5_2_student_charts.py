# Name: <Ayush kumar> | Roll No: <RU-25-10343> | Unit: 5 | Question: 5.2
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
subjects = ["Maths", "Physics", "Chemistry", "English", "CS"]
df = pd.DataFrame(rng.integers(30, 100, (24, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i + 1}" for i in range(24)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    return "A" if p >= 90 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 40 else "F"

df["Grade"] = df["Percentage"].apply(grade)
avg = df[subjects].mean()
print(avg.round(2))
print(df["Grade"].value_counts())

# (a) Bar chart
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, avg, color=["#4c72b0", "#55a868", "#c44e52", "#8172b2", "#ccb974"], label="Average marks")
for b in bars:
    plt.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5, f"{b.get_height():.1f}", ha="center")
plt.title("Average Marks per Subject"); plt.ylabel("Marks"); plt.grid(axis="y", alpha=0.3); plt.legend()
plt.savefig("bar_chart.png", dpi=300, bbox_inches="tight"); plt.close()

# (b) Pie chart
counts = df["Grade"].value_counts()
explode = [0.1 if i == 0 else 0 for i in range(len(counts))]
plt.figure(figsize=(6, 6))
plt.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True)
plt.title("Grade Distribution"); plt.legend(title="Grade", loc="best")
plt.savefig("pie_chart.png", dpi=300, bbox_inches="tight"); plt.close()

# (c) Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, color="#4c72b0", edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentage"); plt.xlabel("Percentage"); plt.ylabel("Students")
plt.grid(alpha=0.3); plt.legend()
plt.savefig("histogram.png", dpi=300, bbox_inches="tight"); plt.close()
print("Saved bar_chart.png, pie_chart.png, histogram.png")
