import requests

site = [
    "https://github.com",
    "https://this-site-does-not-exist-12345.com",
    "https://www.python.org",
]

for url in site:
    try:
        answer = requests.get(url, timeout=5)
        print(url, "ANSWERED", answer.status_code)
    except requests.exceptions.RequestException as error:
        print(url, "FAILED", type(error).__name__)
