def get_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"

def get_remark(score):
    grade = get_grade(score)
    if grade == "A":
        return "Excellent"
    if grade == "B":
        return "Very Good"
    if grade == "C":
        return "Good"
    if grade == "D":
        return "Pass"
    return "Needs Improvement"

def print_result(student):
    name = student["name"]
    score = student["score"]
    grade = get_grade(score)
    remark = get_remark(score)
    print(f"{name}: Score = {score}, Grade = {grade}, Remark = {remark}")

students = [
    {"name": "Ada", "score": 94},
    {"name": "Tunde", "score": 82},
    {"name": "Zainab", "score": 71},
    {"name": "Emeka", "score": 56},
]

for student in students:
    print_result(student)
