import re


def normalize_phone(phone_number) -> str:
    # звернула увагу, що в умові не сказано про те що у функію можуть передаватися тільки рядки, тому додала перевірку
    try:
        phone_number = re.sub(r'[^\d+]', '', phone_number)
        phone_number = re.sub(r'\++', '+', phone_number)

        if re.fullmatch(r"\+380\d{9}", phone_number):
            return phone_number
        if re.fullmatch(r"380\d{9}", phone_number):
            return "+" + phone_number
        if re.fullmatch(r"0\d{9}", phone_number):
            return "+38" + phone_number
        
        return f"Некоректний номер телефону: {phone_number}"
    
    except Exception:
        return f"Значення {phone_number} не є рядком"

raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)


assert normalize_phone("0503881850") == "+380503881850"
assert (normalize_phone("5038818505676")) == "Некоректний номер телефону: 5038818505676"
assert (normalize_phone(503881850)) == "Значення 503881850 не є рядком"
assert (normalize_phone(None)) == "Значення None не є рядком"