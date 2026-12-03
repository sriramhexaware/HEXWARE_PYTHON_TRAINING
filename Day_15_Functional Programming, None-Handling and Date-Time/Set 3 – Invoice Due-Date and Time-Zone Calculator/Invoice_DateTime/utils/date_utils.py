from zoneinfo import ZoneInfo
from datetime import timedelta


def convert_timezone(invoice_datetime):
    utc_time = invoice_datetime.astimezone(ZoneInfo("UTC"))
    india_time = utc_time.astimezone(ZoneInfo("Asia/Kolkata"))
    new_york_time = utc_time.astimezone(ZoneInfo("America/New_York"))

    return utc_time, india_time, new_york_time


def next_working_day(start_date, holidays):
    next_date = start_date + timedelta(days=1)

    while next_date.weekday() >= 5 or next_date in holidays:
        next_date += timedelta(days=1)

    return next_date