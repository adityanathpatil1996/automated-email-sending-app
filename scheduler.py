from datetime import datetime, timedelta
import calendar
import time

from email_sender import send_email


def get_next_run(frequency, scheduled_time, current_time, weekday=None, day=None):

    if frequency == "daily":

        next_run = datetime.combine(
            current_time.date(),
            scheduled_time
        )

        if next_run <= current_time:
            next_run += timedelta(days=1)

    elif frequency == "weekly":

        days_ahead = (weekday - current_time.weekday()) % 7

        next_date = current_time.date() + timedelta(days=days_ahead)

        next_run = datetime.combine(next_date, scheduled_time)

        if next_run <= current_time:
            next_run += timedelta(days=7)

    elif frequency == "monthly":

        year = current_time.year
        month = current_time.month

        while True:

            last_day = calendar.monthrange(year, month)[1]

            if day <= last_day:
                next_date = datetime(year, month, day).date()
                next_run = datetime.combine(next_date, scheduled_time)

                if next_run > current_time:
                    break

            if month == 12:
                year += 1
                month = 1
            else:
                month += 1

    return next_run


def schedule_email(email, password, message):

    frequency = input("Choose frequency (daily/weekly/monthly): ").lower()

    if frequency not in ["daily", "weekly", "monthly"]:
        raise ValueError("Invalid frequency.")

    weekday = None
    day = None

    if frequency == "weekly":
        weekday = int(input("Enter weekday (0=Monday, 6=Sunday): "))

        if weekday < 0 or weekday > 6:
            raise ValueError("Weekday must be between 0 and 6.")

    elif frequency == "monthly":
        day = int(input("Enter day of month (1-31): "))

        if day < 1 or day > 31:
            raise ValueError("Day must be between 1 and 31.")

    scheduled_time = input("Enter sending time (HH:MM): ")

    scheduled_time = datetime.strptime(
        scheduled_time,
        "%H:%M"
    ).time()

    while True:

        current_time = datetime.now()

        next_run = get_next_run(
            frequency,
            scheduled_time,
            current_time,
            weekday,
            day
        )

        delay = (next_run - current_time).total_seconds()

        print(f"Next email scheduled for: {next_run}")
        print(f"Waiting for {delay:.0f} seconds...")

        time.sleep(delay)

        send_email(email, password, message)
