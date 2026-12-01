import sys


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


GROUPS = ["tea-curious", "gift-buyers", "daily-drinkers"]

if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    path = "data/SUBSCRIBERS.csv"
    print("subscribers", count_total(path))
    for group in GROUPS:
        print(group, count_in_group(path, group))
