# database.py: everything that talks to Postgres lives here.

import psycopg


# Opens the "watchdog" notebook.
# autocommit=True means every line is saved straight away.
def connect():
    return psycopg.connect("dbname=watchdog", autocommit=True)


# Writes one line on the "checks" page.
# db is the open notebook. result is what check_site() found.
# The %s marks are empty boxes. Postgres fills them safely from the list below.
def save_check(db, result):
    db.execute(
        "INSERT INTO checks (url, ok, status, error) VALUES (%s, %s, %s, %s)",
        [result["url"], result["ok"], result["status"], result["error"]],
    )
