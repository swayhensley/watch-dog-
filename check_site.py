# check_site.py: visits every site and saves what happened.

import requests

import database

# The sites Watchdog looks after. Add a new one here.
SITES = [
    "https://github.com",
    "https://this-site-does-not-exist-12345.com",
    "https://www.python.org",
]


# Visits one site and gives back what happened.
# It never crashes on a dead site. It reports the problem instead.
def check_site(url):
    try:
        # Wait at most 5 seconds, so one slow site can't block the others.
        answer = requests.get(url, timeout=5)
    except requests.exceptions.RequestException as error:
        # No answer at all, so there is no status number to save.
        return {"url": url, "ok": False, "status": None, "error": type(error).__name__}

    # The site answered. answer.ok is False for errors like 404 or 500.
    if answer.ok:
        problem = None
    else:
        problem = f"HTTP {answer.status_code}"
    return {"url": url, "ok": answer.ok, "status": answer.status_code, "error": problem}


# Prints one result on the screen, so we can see it working.
def show(result):
    if result["ok"]:
        print(result["url"], "UP", result["status"])
    else:
        print(result["url"], "DOWN", result["error"])


# The main job: open the notebook, then check, show and save each site.
def main():
    with database.connect() as db:
        for url in SITES:
            result = check_site(url)
            show(result)
            database.save_check(db, result)


# Start here when you run: python check_site.py
if __name__ == "__main__":
    main()
