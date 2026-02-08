from datetime import datetime
import re

def get_days_from_today(date: str) -> int | None:
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date):
        return None

    try:
        given_date = datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return None

    today = datetime.today()
    return (today - given_date).days


date_input = input("Введіть дату: ")
days = get_days_from_today(date_input)
if days is None:
    print("Невірний формат дати")
else:
    print(f"Різниця {days} днів")

assert get_days_from_today("2000-02-05") > 0
assert get_days_from_today("2030-02-09") < 0
assert get_days_from_today("20-02-09") == None
assert get_days_from_today("2O26-O1-O9") == None
assert get_days_from_today("2O26-56-32") == None