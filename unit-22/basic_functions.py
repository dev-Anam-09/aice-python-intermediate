def greet_user(name):
    print(f"Hello, {name}! Welcome to Python intermediate functions.")

def calculate_area(length, width):
    area = length * width
    return area

greet_user("Ada")
greet_user("Tunde")

area_1 = calculate_area(5, 3)
print(f"The area of a 5x3 rectangle is: {area_1}")

area_2 = calculate_area(10, 4)
print(f"The area of a 10x4 rectangle is: {area_2}")
