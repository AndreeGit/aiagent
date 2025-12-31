from functions.get_files_info import get_files_info

test_dirs = [".", "pkg", "/bin", "../"]

for current_dir in test_dirs:
    print(f"Result for '{current_dir}' directory:")
    print(get_files_info("calculator", current_dir))


