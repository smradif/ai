numbers = [1,2,3,4,5]
doubled = [i * 2 for i in numbers if i > 3 ]
doubled_walrus = [result for i in numbers if (result := i * 2) > 6]
print("Standard:", doubled)
print("Walrus:", doubled_walrus)
