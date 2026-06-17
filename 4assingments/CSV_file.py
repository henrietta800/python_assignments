import csv
import os

filename = input("Enter CSV file name (with .csv): ")

if os.path.exists(filename):
    print("File existing")
else:
    print("File does not exist. Creating file")

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Age", "Gender"])

name = input("Enter your name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ")

with open(filename, "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, age, gender])

print("Record added successfully.")