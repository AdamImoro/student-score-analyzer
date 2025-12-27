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
students =["Adam", "Goodness", "John", "Peter", "Micheal"]
for i in range(3):
    print(f"The average value per {subjects[i]} is {average_per_subject[i]}")

# Top student
average_score_per_student = data.mean(axis=1)
print(f"{students[average_score_per_student.argmax()]} is Top student with an average score of {average_score_per_student.max()}")

#Hardest Subject 
hardest_subject = data.mean(axis=0)
print(f"The hardest subject is{subjects[hardest_subject.argmin()]}")