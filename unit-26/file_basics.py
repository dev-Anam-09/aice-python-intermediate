filename = "notes.txt"

lines_to_write = [
    "I am aboy.\n",
    "i love food.\n"
    "i wish to go to egypt.\n",
    "omoooooooooooo.\n",
]

with open(filename, "w", encoding="utf-8") as file:
    file.writelines(lines_to_write)

with open(filename, "r", encoding="utf-8") as file:
    lines = file.readlines()

for index, line in enumerate(lines, start=1):
    print(f"{index}: {line.rstrip()}")
