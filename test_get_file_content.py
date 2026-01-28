from functions.get_file_content import get_file_content

get_file_content("calculator", "main.py")
print("-----"*10)
get_file_content("calculator", "pkg/calculator.py")
print("-----"*10)
get_file_content("calculator", "/bin/cat")
print("-----"*10)
get_file_content("calculator", "lorem.txt")
# print("-----"*10)
# get_file_content("calculator", "pkg/does_not_exist.txt")
