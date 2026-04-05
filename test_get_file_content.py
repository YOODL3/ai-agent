from functions.get_file_content import get_file_content

print("Result for 'lorem.txt':")
lorem_content = get_file_content("calculator", "lorem.txt")
print(f"Total length returned: {len(lorem_content)}")
# Just print the very end of the string to see the truncation message!
print(f"End of file: ... {lorem_content[-100:]}\n")

print("Result for 'main.py':")
print(get_file_content("calculator", "main.py"))
print("\n" + "="*40 + "\n") # Adding a separator line to make it easy to read

print("Result for 'pkg/calculator.py':")
print(get_file_content("calculator", "pkg/calculator.py"))
print("\n" + "="*40 + "\n")

print("Result for '/bin/cat' (Should be an error):")
print(get_file_content("calculator", "/bin/cat"))
print("\n" + "="*40 + "\n")

print("Result for 'pkg/does_not_exist.py' (Should be an error):")
print(get_file_content("calculator", "pkg/does_not_exist.py"))