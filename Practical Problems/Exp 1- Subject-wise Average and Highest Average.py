import numpy as np

student_scores = np.array([
    list(map(int, input(f"Enter marks for student {i+1} (Math Science English History): ").split()))
    for i in range(4)
])

avg = np.mean(student_scores, axis=0)
subjects = ["Math", "Science", "English", "History"]

for i in range(4):
    print(subjects[i], "Average:", avg[i])

print("Highest Average Subject:", subjects[np.argmax(avg)])
