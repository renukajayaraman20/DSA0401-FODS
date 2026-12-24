import numpy as np

subjects = ["Math", "Science", "English", "History"]

student_scores = np.zeros((4, 4), dtype=int)

print("Enter marks of 4 students in Math, Science, English and History")

for i in range(4):
    print("Student", i + 1)
    for j in range(4):
        student_scores[i][j] = int(input(subjects[j] + ": "))

print("\nStudent Scores Matrix:")
print(student_scores)

subject_avg = np.mean(student_scores, axis=0)

print("\nSubject-wise Average Scores:")
for i in range(4):
    print(subjects[i], ":", subject_avg[i])

highest = np.argmax(subject_avg)

print("\nSubject with Highest Average:", subjects[highest])
print("Highest Average Score:", subject_avg[highest])
