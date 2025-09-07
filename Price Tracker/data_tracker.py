import requests
from requests.exceptions import HTTPError

def get_api_key():
    api_key = input("Please Enter your API key:\n>")
    return api_key

def get_data():

    key = get_api_key()
    url = f"https://data.fixer.io/api/latest?access_key={key}" # 5d63bfa1fb5f9af50b741742d709e0fe
    try:
        response = requests.get(url)
        response.raise_for_status()
        result = response.json()
    except HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"Other error occurred: {err}")
    else:
        print("Success!, You Successfully connected to the api")
        return result

