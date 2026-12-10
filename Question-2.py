dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'c': 4, 'd': 5, 'e': 6}

def merge():
    return {**dict1, **dict2}

print("dict1:", dict1)
print("dict2:", dict2)
print("Merged dictionary:", merge())
