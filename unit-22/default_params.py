def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

result_default = greet("Ada")
print(result_default)

result_custom = greet("Tunde", greeting="Good morning")
print(result_custom)
