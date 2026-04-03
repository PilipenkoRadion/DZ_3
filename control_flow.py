def is_even(number):
    if number % 2 == 0:
        print("Парное число")
    else:
        print("Не парное число")

is_even(4)
is_even(5)

def is_even_v1(numbers):
    return [x for x in numbers if x % 2 == 0]
print(is_even_v1([1,2,3,4,5,6,7,8,9,10,11,12]))