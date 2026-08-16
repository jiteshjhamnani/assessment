import requests
import pandas as pd
import matplotlib.pyplot as plt


url = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

response = requests.get(url, timeout=10)

if response.status_code != 200:
    print("Failed to fetch data from API.")
    print("Status code:", response.status_code)
    exit()

data = response.json()

print("Successfully fetched student data.")
print("Number of students:", len(data))

df = pd.DataFrame(data)

score_columns = [
    "math_score",
    "history_score",
    "physics_score",
    "chemistry_score",
    "biology_score",
    "english_score",
    "geography_score"
]


average_scores = df[score_columns].mean()

print("\nAverage Score by Subject:")

for subject, average in average_scores.items():
    print(f"{subject}: {average:.2f}")


plt.figure(figsize=(10, 6))

average_scores.plot(kind="bar")

plt.title("Average Student Score by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Score")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("average_scores.png")
plt.show()
plt.close()