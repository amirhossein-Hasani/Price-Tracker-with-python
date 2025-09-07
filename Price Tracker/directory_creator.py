from pathlib import Path

def create_directory():

    directory_name = Path("../Daily Currency Tracker/")
    try:
        directory_name.mkdir()
        print(f"Directory '{directory_name}' created successfully.")
    except FileExistsError:
        print(f"Directory '{directory_name}' already exists.")
    except PermissionError:
        print(f"Permission denied: Unable to create '{directory_name}'.")
    except Exception as err:
        print(f"An error occurred: {err}")
