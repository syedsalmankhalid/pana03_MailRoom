# Task
You build Mailroom, a small COMMAND-LINE Python tool for a newsletter, from an empty folder. It counts subscribers, checks an issue before it goes out, and sends it to a practice mail server. Each step brings in one new idea, when the project needs it. At the end, Mailroom moves into the Email Studio you already built and checks its emails with code.
Each issue welcomes the people who joined in the last 30 days, and the newsletter goes out on the first Monday of each month.

## - Mailroom is a command-line tool for one newsletter: Kettlebird Tea's Steep Club. 
### It reads the subscribers, checks an issue, and sends it to a practice mail server.

### - Use uv for everything.
e.g
uv run mailroom.py subscribers --since-days 30 --run-date 2026-11-20

### - Never use a real person's email address. Use @example.com, and @resend.dev for practice sends.
### - Commit and push after every step.

27 steps, 0 to 26
Python only
you write the prompts
tests first
no real emails are sent

# Your project at the end
mailroom/
├── AGENTS.md            the rules, one more per step
├── CLAUDE.md            one line: @AGENTS.md
├── REVIEW.md            what a reviewer checks
├── data/                subscribers, new sign-ups
├── issues/  docs/       an issue, and its rules
├── src/mailroom/        one module per job
├── tests/               every behavior, as a test
├── notes/predictions.md your predictions
└── .github/             checks, template, owners