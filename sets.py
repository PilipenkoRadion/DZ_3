def union_sets(a, b):
    return a | b

def is_subset(a, b):
    return a.issubset(b)

set1 = {1, 2, 3}
set2 = {3, 4, 5}

print(union_sets(set1, set2))
print(is_subset({1, 2}, set1))
print(is_subset(set1, set2))
