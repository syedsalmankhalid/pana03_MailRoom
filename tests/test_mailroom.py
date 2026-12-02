from datetime import date

from mailroom import (
    check_footer,
    check_greeting,
    check_issue,
    check_link,
    check_preview,
    check_subject,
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


# step 3: checking an issue's subject (docs/email-rules.md rule 1)


def test_subject_the_steep_club_opens_monday_has_no_problems() -> None:
    assert check_subject("Subject: The Steep Club opens Monday\n") == []


def test_subject_of_exactly_50_characters_has_no_problems() -> None:
    issue = "Subject: Your Steep Club box ships on Monday with new teas.\n"
    assert check_subject(issue) == []


def test_subject_of_51_characters_is_too_long() -> None:
    issue = "Subject: Your Steep Club box ships on Monday with fresh teas\n"
    assert check_subject(issue) == ["too long"]


def test_empty_subject_is_empty() -> None:
    assert check_subject("Subject:\n") == ["empty"]


def test_subject_of_only_spaces_is_empty() -> None:
    assert check_subject("Subject:     \n") == ["empty"]


def test_no_subject_line_is_missing() -> None:
    issue = "Preview: Your monthly tea box, chosen by our blenders.\n"
    assert check_subject(issue) == ["missing"]


# step 4: the other rules in docs/email-rules.md

PREVIEW_90 = (
    "Your monthly tea box, chosen by our blenders. "
    + "Founding members get the first box free. Yes"
)


def test_preview_of_exactly_90_characters_has_no_problems() -> None:
    issue = "Subject: The Steep Club opens Monday\n" + "Preview: " + PREVIEW_90 + "\n"
    assert check_preview(issue) == []


def test_preview_of_91_characters_is_too_long() -> None:
    issue = "Subject: The Steep Club opens Monday\n" + "Preview: " + PREVIEW_90 + "!\n"
    assert check_preview(issue) == ["too long"]


def test_greeting_with_first_name_has_no_problems() -> None:
    issue = "Subject: Hello\n" + "Preview: Hi\n" + "\n" + "Hi {{first_name}},\n"
    assert check_greeting(issue) == []


def test_greeting_without_first_name_is_missing() -> None:
    issue = "Subject: Hello\n" + "Preview: Hi\n" + "\n" + "Hi there,\n"
    assert check_greeting(issue) == ["missing"]


def test_one_link_has_no_problems() -> None:
    issue = "Hi {{first_name}},\n" + "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
    assert check_link(issue) == []


def test_two_links_is_more_than_one_link() -> None:
    issue = (
        "Hi {{first_name}},\n"
        + "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
        + "[See the teas](https://kettlebird.example/teas)\n"
    )
    assert check_link(issue) == ["more than one link"]


def test_footer_as_in_issue_01_has_no_problems() -> None:
    issue = (
        "Steep well,\n"
        + "The Kettlebird Tea team\n"
        + "\n"
        + "You're getting this because you joined the Kettlebird Tea waitlist.\n"
        + "Kettlebird Tea, {{company_address}} · Unsubscribe: {{unsubscribe_url}}\n"
    )
    assert check_footer(issue) == []


def test_footer_without_unsubscribe_is_missing_unsubscribe() -> None:
    issue = (
        "Steep well,\n"
        + "The Kettlebird Tea team\n"
        + "\n"
        + "You're getting this because you joined the Kettlebird Tea waitlist.\n"
        + "Kettlebird Tea, {{company_address}}\n"
    )
    assert check_footer(issue) == ["missing unsubscribe"]


# step 4: checking a whole issue


def test_issue_01_has_no_problems() -> None:
    with open("issues/issue-01.md", encoding="utf-8") as file:
        issue = file.read()
    assert check_issue(issue) == []


def test_issue_with_long_subject_and_two_links_lists_both_problems() -> None:
    issue = (
        "Subject: Your Steep Club box ships on Monday with fresh teas\n"
        + "Preview: Your monthly tea box, chosen by our blenders. "
        + "Founding members get the first box free.\n"
        + "\n"
        + "Hi {{first_name}},\n"
        + "\n"
        + "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
        + "[See the teas](https://kettlebird.example/teas)\n"
        + "\n"
        + "Steep well,\n"
        + "The Kettlebird Tea team\n"
        + "\n"
        + "You're getting this because you joined the Kettlebird Tea waitlist.\n"
        + "Kettlebird Tea, {{company_address}} · Unsubscribe: {{unsubscribe_url}}\n"
    )
    assert check_issue(issue) == ["subject: too long", "link: more than one link"]
