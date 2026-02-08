import random
import re

def get_numbers_ticket(min, max, quantity) -> list:
    
    if not re.fullmatch(r'\d+', str(min)) or not re.fullmatch(r'\d+', str(max)) or not re.fullmatch(r'\d+', str(quantity)):
       return []

    min = int(min)
    max = int(max)
    quantity = int(quantity)

    #тут я вирішила перевірити не тільки вказані значення, але і логічний діапазон
    if min < 1 or max > 1000 or quantity > (max - min + 1):
        return []
    
    lot = random.sample(range(min, max + 1), quantity)
    lot.sort()
    return lot


min_input = input ("Ввдіть мінімальне значення: ")
max_input = input("Введіть максимальне значення: ")
quantity_input = input("Введіть кількість чисел, які потрібно вибрати ")

lottery_numbers = get_numbers_ticket(min_input, max_input, quantity_input)
print("Ваші лотерейні числа:", lottery_numbers)



assert get_numbers_ticket(1, 49, 6) != []       # валідний
assert get_numbers_ticket(-1, 49, 6) == []      # мінімум < 1
assert get_numbers_ticket(3, 5, 4) == []        # не можна взяти 4 числа з 3
assert get_numbers_ticket(5, "N", 3) == []      # текст
assert get_numbers_ticket(50, 10, 5) == []      # мінімум більше максимума
assert get_numbers_ticket(0, 1001, 2000) == []  # порушений логічний діапазон