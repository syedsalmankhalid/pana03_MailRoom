from datetime import date

from mailroom import (
    count_in_group,
    count_joined_since,
    count_total,
    joined_recently,
    next_send,
)

PATH = "data/SUBSCRIBERS.csv"
RUN_DATE = date.fromisoformat("2026-11-20")


# step 1: counting


def test_counts_24_subscribers_in_total() -> None:
    assert count_total(PATH) == 24


def test_counts_8_tea_curious_subscribers() -> None:
    assert count_in_group(PATH, "tea-curious") == 8


def test_counts_8_gift_buyers_subscribers() -> None:
    assert count_in_group(PATH, "gift-buyers") == 8


def test_counts_8_daily_drinkers_subscribers() -> None:
    assert count_in_group(PATH, "daily-drinkers") == 8


# step 2: dates


def test_counts_7_joined_in_last_30_days_before_2026_11_20() -> None:
    assert count_joined_since(PATH, RUN_DATE, 30) == 7


def test_joined_exactly_30_days_before_run_date_counts() -> None:
    assert joined_recently("2026-10-21", RUN_DATE, 30)


def test_next_send_after_2026_11_20_is_first_monday_of_december() -> None:
    assert next_send(date.fromisoformat("2026-11-20")) == date.fromisoformat("2026-12-07")


def test_next_send_crosses_year_end_to_first_monday_of_january() -> None:
    assert next_send(date.fromisoformat("2026-12-07")) == date.fromisoformat("2027-01-04")


def test_next_send_after_leap_day_is_first_monday_of_march() -> None:
    assert next_send(date.fromisoformat("2028-02-29")) == date.fromisoformat("2028-03-06")
