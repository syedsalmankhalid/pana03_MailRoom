import sys
from datetime import date, timedelta


def count_total(path: str) -> int:
    with open(path, encoding="utf-8") as file:
        text = file.read()
    lines = [line for line in text.splitlines() if line]
    return len(lines) - 1  # minus the header line


def count_in_group(path: str, group: str) -> int:
    with open(path, encoding="utf-8") as file:
        text = file.read()
    count = 0
    for line in text.splitlines():
        if line:
            parts = line.split(",")
            if parts[3] == group:
                count += 1
    return count


def joined_recently(joined_on: str, run_date: date, days: int) -> bool:
    joined = date.fromisoformat(joined_on)
    cutoff = run_date - timedelta(days=days)
    return joined >= cutoff and joined <= run_date


def count_joined_since(path: str, run_date: date, days: int) -> int:
    with open(path, encoding="utf-8") as file:
        text = file.read()
    count = 0
    for line in text.splitlines():
        if line:
            parts = line.split(",")
            # skip the header, whose joined_on column is the word "joined_on"
            if parts[4] != "joined_on" and joined_recently(parts[4], run_date, days):
                count += 1
    return count


def next_send(run_date: date) -> date:
    day = run_date + timedelta(days=1)
    while day.day != 1:  # walk to the 1st of the next month
        day = day + timedelta(days=1)
    while day.weekday() != 0:  # then to the first Monday (Monday == 0)
        day = day + timedelta(days=1)
    return day


GROUPS = ["tea-curious", "gift-buyers", "daily-drinkers"]
PATH = "data/SUBSCRIBERS.csv"

# --- command line: the only place that may read today's date ---
if len(sys.argv) > 1:
    command = sys.argv[1]

    run_date_text = ""
    since_days_text = ""
    index = 2
    while index < len(sys.argv) - 1:
        if sys.argv[index] == "--run-date":
            run_date_text = sys.argv[index + 1]
        if sys.argv[index] == "--since-days":
            since_days_text = sys.argv[index + 1]
        index += 1

    if run_date_text:
        run_date = date.fromisoformat(run_date_text)
    else:
        run_date = date.today()

    if command == "subscribers":
        print("subscribers", count_total(PATH))
        for group in GROUPS:
            print(group, count_in_group(PATH, group))
        if since_days_text:
            days = int(since_days_text)
            print("joined in the last", days, "days", count_joined_since(PATH, run_date, days))

    if command == "next-send":
        print("next send", next_send(run_date))
