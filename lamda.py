is_even = lambda x: "парное" if x % 2 == 0 else "не парное"
print(is_even(5))

"""Сделал два варианта"""
list_test = [1,2,3,4,5]
even_test = list(filter(lambda x: x % 2 == 0, list_test))
print((even_test))