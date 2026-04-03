def average(numbers):
    return sum(numbers) // len(numbers)

print(average([1,2,3,4,5]))
print(average([10,20,30]))


def list_return(list1, list2):
    return list(set(list1) & set(list2))

print(list_return([1,2,3,4,5,6,5,6,11], [3,4,5,6]))