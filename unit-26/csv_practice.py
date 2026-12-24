import csv

REGISTRY_FILE = "students_v2.csv"
fieldnames = ["Name", "Country", "Score", "Grade"]

students = [
    {"Name": "Amara Diallo", "Country": "Senegal", "Score": 88, "Grade": "A"},
    {"Name": "Kofi Mensah", "Country": "Ghana", "Score": 45, "Grade": "F"},
    {"Name": "Ngozi Adeyemi", "Country": "Nigeria", "Score": 92, "Grade": "A"},
    {"Name": "Zainab Musa", "Country": "Nigeria", "Score": 76, "Grade": "B"},
]

with open(REGISTRY_FILE, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(students)

with open(REGISTRY_FILE, "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"{row['Name']:<22} | {row['Country']:<10} | {row['Score']:>3} | {row['Grade']}")
