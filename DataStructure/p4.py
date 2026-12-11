import csv
with open("students.csv","r") as file:
    data=csv.reader(file)

    for row in data:
        print(row)