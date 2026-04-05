from functions.get_files_info import get_files_info

# Test 1
print("Result for current directory:")
print(get_files_info("calculator", "."))

# Test 2 (I added \n to make a blank line so it's easier to read!)
print("\nResult for 'pkg' directory:")
print(get_files_info("calculator", "pkg"))

# Test 3
print("\nResult for '/bin' directory:")
print(get_files_info("calculator", "/bin"))

# Test 4
print("\nResult for '../' directory:")
print(get_files_info("calculator", "../"))