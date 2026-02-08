from datetime import datetime, timedelta
import re


def get_birthdays_list(users):
    today = datetime.today().date()
    end_date = today + timedelta(days=6)

    birthdays_list = []
        
    for user in users:
        name = user.get("name")
        bday_str = user.get("birthday")

        if not re.fullmatch(r"\d{4}\.\d{2}\.\d{2}", bday_str):
            continue
        
        bday = datetime.strptime(bday_str, "%Y.%m.%d").date()

        bday_this_year = bday.replace(year=today.year)
        if bday_this_year < today:
            bday_this_year = bday.replace(year = today.year + 1)

        if today <= bday_this_year <= end_date:
            
            if bday_this_year.weekday() == 5:
                congratulation_date = bday_this_year + timedelta(days=2)
            elif bday_this_year.weekday() == 6:
                congratulation_date = bday_this_year + timedelta(days=1)
            else:
                congratulation_date = bday_this_year

            birthdays_list.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return birthdays_list

users = [
    {"name": "John Doe", "birthday": "1985.02.23"},
    {"name": "Jane Smith", "birthday": "1990.02.27"},
    {"name": "John Smith", "birthday": "1985.02.02"},
    {"name": "Jane Doe", "birthday": "1985.02.14"},
]


birthdays_list = get_birthdays_list(users)
print("Список привітань на цьому тижні:", birthdays_list)

