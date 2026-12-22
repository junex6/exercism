import calendar
from datetime import date

WEEKDAYS = {
    "Monday": calendar.MONDAY,
    "Tuesday": calendar.TUESDAY,
    "Wednesday": calendar.WEDNESDAY,
    "Thursday": calendar.THURSDAY,
    "Friday": calendar.FRIDAY,
    "Saturday": calendar.SATURDAY,
    "Sunday": calendar.SUNDAY,
}

ORDINALS = {
    "first": 0,
    "second": 1,
    "third": 2,
    "fourth": 3,
    "fifth": 4,
}


# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


def meetup(year, month, week, day_of_week):
    weekday = WEEKDAYS.get(day_of_week)
    month_weeks = calendar.monthcalendar(year, month)
    days = [row[weekday] for row in month_weeks if row[weekday] != 0]

    if week in ORDINALS:
        index = ORDINALS[week]
        if index >= len(days):
            raise MeetupDayException("That day does not exist.")
        day = days[index]
    elif week == "last":
        day = days[-1]
    elif week == "teenth":
        teenth_days = [d for d in days if 13 <= d <= 19]
        if not teenth_days:
            raise MeetupDayException("That day does not exist.")
        day = teenth_days[0]

    return date(year, month, day)
