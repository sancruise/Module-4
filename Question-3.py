d = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'cherry': 'black'}
by_keys = dict(sorted(d.items()))
by_values = dict(sorted(d.items(), key=lambda item: item[1]))
print("Original dictionary:", d)
print("Sorted by keys:", by_keys)
print("Sorted by values:", by_values)
