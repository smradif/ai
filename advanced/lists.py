matrix = [[1,2,3], [4,5,6], [7,8,9]]
flattened = [num for row in matrix for num in row]
print(f"Flattened: {flattened}")

numbers = [1,2,3,4,5, 6]
result = ["even" if n % 2 == 0 else "odd"  for n in numbers]
print(result)
