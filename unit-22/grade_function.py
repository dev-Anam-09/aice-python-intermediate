def get_letter_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"

print(f"Score 95: {get_letter_grade(95)}")
print(f"Score 82: {get_letter_grade(82)}")
print(f"Score 58: {get_letter_grade(58)}")
