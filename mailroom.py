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


MAX_SUBJECT_LENGTH = 50  # docs/email-rules.md, rule 1


def check_subject(issue_text: str) -> list[str]:
    lines = issue_text.splitlines()
    # rule 1: the issue must start with a "Subject:" line
    if len(lines) == 0 or not lines[0].startswith("Subject:"):
        return ["missing"]
    subject = lines[0].removeprefix("Subject:").strip()
    if subject == "":
        return ["empty"]
    if len(subject) > MAX_SUBJECT_LENGTH:
        return ["too long"]
    return []


MAX_PREVIEW_LENGTH = 90  # docs/email-rules.md, rule 2


def check_preview(issue_text: str) -> list[str]:
    lines = issue_text.splitlines()
    # rule 2: the second line must be a "Preview:" line
    if len(lines) < 2 or not lines[1].startswith("Preview:"):
        return ["missing"]
    preview = lines[1].removeprefix("Preview:").strip()
    if preview == "":
        return ["empty"]
    if len(preview) > MAX_PREVIEW_LENGTH:
        return ["too long"]
    return []


def check_greeting(issue_text: str) -> list[str]:
    # rule 3: greet the reader with {{first_name}}
    if "{{first_name}}" in issue_text:
        return []
    return ["missing"]


def check_link(issue_text: str) -> list[str]:
    # rule 4: exactly one link written as [Button text](https://...)
    count = 0
    for line in issue_text.splitlines():
        if "](https://" in line:
            count += 1
    if count == 0:
        return ["missing"]
    if count > 1:
        return ["more than one link"]
    return []


def check_footer(issue_text: str) -> list[str]:
    # rule 5: the last two lines (ignoring blank lines) are the footer
    lines = [line for line in issue_text.splitlines() if line.strip()]
    if len(lines) < 2:
        return ["missing footer"]
    reason_line = lines[len(lines) - 2]
    last_line = lines[len(lines) - 1]
    problems: list[str] = []
    if not reason_line.startswith("You're getting this because"):
        problems.append("missing reason")
    if not ("Unsubscribe: {{unsubscribe_url}}" in last_line):
        problems.append("missing unsubscribe")
    return problems


def check_issue(issue_text: str) -> list[str]:
    # every rule, in the order of docs/email-rules.md, each problem labelled
    problems: list[str] = []
    for problem in check_subject(issue_text):
        problems.append("subject: " + problem)
    for problem in check_preview(issue_text):
        problems.append("preview: " + problem)
    for problem in check_greeting(issue_text):
        problems.append("greeting: " + problem)
    for problem in check_link(issue_text):
        problems.append("link: " + problem)
    for problem in check_footer(issue_text):
        problems.append("footer: " + problem)
    return problems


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

    if command == "check":
        if len(sys.argv) > 2:
            with open(sys.argv[2], encoding="utf-8") as file:
                issue_text = file.read()
            problems = check_issue(issue_text)
            if len(problems) == 0:
                print("no problems")
            for problem in problems:
                print(problem)
        else:
            print("usage: uv run mailroom.py check <issue file>")
