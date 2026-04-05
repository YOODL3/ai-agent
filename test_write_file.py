# Note: If your file is named something else (like function.py), adjust this import!
from functions.function import write_file

print("Test 1: Writing to an existing file")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print("\nTest 2: Writing to a new file in a subdirectory (pkg)")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print("\nTest 3: Attempting to write out of bounds (Should Error!)")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))