import rarfile

# Replace these with your actual file paths
rar_file_path = 'TitanInjector [PRO] - x64 + ModMenu [YimMenuV2].rar'
extract_to_folder = 'Injector/'
password_str = 'titan'

try:
    with rarfile.RarFile(rar_file_path) as rf:
        rf.extractall(path=extract_to_folder, pwd=password_str)
        print("Extraction successful! Files are saved in:", extract_to_folder)
        
except rarfile.RarWrongPassword:
    print("Error: Incorrect password.")
except FileNotFoundError:
    print("Error: The file path was not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")