#Numpy Project for Student Score Analyer
import numpy as np
# Data for engish , maths, science respectively
data = np.array([[80, 60, 74], [60, 70, 45], [80, 76, 67], [58, 93, 95], [81, 71, 65]])
print(data)
print(data.shape )#(n_students, n_subbjects)

# Calcaluting the average per sunject

average_per_subject = data.sum(axis=0)/ data.shape[0]

print(average_per_subject)

#Average value for English
subjects =["English", "Maths", "Science"]
for i in range(3):
    print(f"The average value per {subjects[i]} is {average_per_subject[i]}")

# Top student
averaage_score_per_student = data.mean(axis=1)
print(averaage_score_per_student.argmax())

#Hardest Subject 

hardest_subject = data.mean(axis=0)
print(f"The subject is {subjects[hardest_subject.argmin()]}")