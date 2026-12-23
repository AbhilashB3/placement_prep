arr = [[1, 2], [3, 4], [5, 6]]
flat = [item for sublist in arr for item in sublist]
print(flat)