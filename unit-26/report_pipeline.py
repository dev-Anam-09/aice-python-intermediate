with open("students.txt", "w") as file:
    file.write("Amara Diallo\n")
    file.write("Kofi Mensah\n")
    file.write("Ngozi Adeyemi\n")

with open("students.txt", "r") as file:
    raw_names = file.readlines()

processed = []
for i, name in enumerate(raw_names, 1):
    clean = name.strip()
    if clean:
        processed.append(f"{i:02d}. {clean}")

with open("student_report.txt", "w") as file:
    file.write("AiCE STUDENT REGISTRY\n")
    file.write("=" * 30 + "\n")
    for entry in processed:
        file.write(entry + "\n")

print(f"Report written: {len(processed)} students processed.")
