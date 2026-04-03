def sqrt(number):
    return number ** 2

print(sqrt(4))

def numbers_return(number1, number2):
    return number1 + number2

print(numbers_return(2122, 2131))




def divide(a,b):
    whole_part = a // b
    remains = a % b
    return whole_part, remains

whole_part, remains = divide(2131, 2122)
print(f"Целая часть: {whole_part}")
print(f"Остача {remains}")