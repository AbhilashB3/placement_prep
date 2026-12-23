arr = [[1, 2], [3, 4], [5, 6]]
result = []
for sublist in arr:
    for item in sublist:
        result.append(item)
print(result)