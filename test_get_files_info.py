from functions.get_files_info import get_files_info

get_files_info("calculator", ".")
print("-----"*10)
get_files_info("calculator", "pkg")
print("-----"*10)
get_files_info("calculator", "/bin")
print("-----"*10)
get_files_info("calculator", "../")
print("-----"*10)