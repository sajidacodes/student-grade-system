import numpy as np

print("--- Wlcome to the student grade entry system ---")
students = [n.strip().lower() for n in input("Enter the students names separated by commas:").split(",")]
subjects = [n.strip().lower() for n in input("Enter the names of the subjects separated by commas:").split(",")]
grades = np.zeros((len(students), len(subjects)))

for i, student in enumerate(students):
  for j, subjeckt in enumerate(subjects):
    grade=float(input(f"Enter student {student} grade in {subjeckt}:"))
    grades[i,j]=grade

student_name= input("Enter the name of the student whose result you want to view:").lower()

if student_name in students:
  index= students.index(student_name)
  print(f"Student result: {student_name.upper()}")
  for j, subject in enumerate(subjects):
    print(f"{subject}: {grades[index, j]}") 
else:
  print("The student is not present.")
 




