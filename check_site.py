import requests

url = "https://github.com"

try:
    answer = requests.get(url, timeout=5)
    print(url, "ANSWERED", answer.status_code)
except requests.exceptions.RequestException as error:
    print(url, "FAILED", type(error).__name__)

