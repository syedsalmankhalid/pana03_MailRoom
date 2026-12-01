from datetime import date

from mailroom import (
    count_in_group,
    count_joined_since,
    count_total,
    joined_recently,
    next_send,
)

PATH = "data/SUBSCRIBERS.csv"

# step 1: counting
assert count_total(PATH) == 24
assert count_in_group(PATH, "tea-curious") == 8
assert count_in_group(PATH, "gift-buyers") == 8
assert count_in_group(PATH, "daily-drinkers") == 8

# step 2: dates
RUN_DATE = date.fromisoformat("2026-11-20")

assert count_joined_since(PATH, RUN_DATE, 30) == 7
assert joined_recently("2026-10-21", RUN_DATE, 30)
assert next_send(date.fromisoformat("2026-11-20")) == date.fromisoformat("2026-12-07")
assert next_send(date.fromisoformat("2026-12-07")) == date.fromisoformat("2027-01-04")
assert next_send(date.fromisoformat("2028-02-29")) == date.fromisoformat("2028-03-06")  # leap day

print("all checks passed")
