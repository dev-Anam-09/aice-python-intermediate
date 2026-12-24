import os


def read_file_safely(filename):
  """Read a file only if it exists. Return content or an error message."""
  if not os.path.exists(filename):
    return None, f"File not found: {filename}"
  with open(filename, "r") as file:
    content = file.read()
  return content, None



with open("registry.txt", "w") as file:
  file.write("Amara Diallo\n")
  file.write("Kofi Mensah\n")


with open("registry.txt", "a") as file:
  file.write("Ngozi Adeyemi\n")
  file.write("Zainab Musa\n")
content, error = read_file_safely("registry.txt")
if error:
  print(f"Error: {error}")
else:
  print("Registry content:")
  for line in content.splitlines():
    print(f"  {line.strip()}")t exist.")
