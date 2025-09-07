from pathlib import Path
import time
import data_tracker

def prices_list():
    ts = time.time()
    price = data_tracker.get_data()
    try:
        price_text = Path(f"../Daily Currency Tracker/timestamp\n=>{ts}")
        price_text.write_text(f"Today's Daily Prices:{price}")
        print(f"File '{ts}' created successfully.")
    except FileExistsError:
        print(f"File '{ts}' already exists.")
    except PermissionError:
        print(f"Permission denied: Unable to create '{ts}'.")
    except Exception as err:
        print(f"An error occurred: {err}")
