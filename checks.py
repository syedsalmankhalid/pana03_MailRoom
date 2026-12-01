from mailroom import count_total, count_in_group

PATH = "data/SUBSCRIBERS.csv"

assert count_total(PATH) == 24
assert count_in_group(PATH, "tea-curious") == 8
assert count_in_group(PATH, "gift-buyers") == 8
assert count_in_group(PATH, "daily-drinkers") == 8

print("all checks passed")
