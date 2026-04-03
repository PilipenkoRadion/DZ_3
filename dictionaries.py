def print_keys(directory):
    for i in directory.keys():
        print(i)

print_keys({"Пайтон": "Джанго", "Джава": "Spring Boot", "C++": "Qt", "C#": "Blazor"})


def dictionary(dict1, dict2):
    return {**dict1, **dict2}

print(dictionary({"Пайтон": "Джанго"}, {"Джава": "Spring Boot", "C++": "Qt", "C#": "Blazor"}))