import dis
import sys

# Display info about the function
def count(num: int = 10):
    for i in range(num):
        print(i)

dis.dis(count)

# Optimize memory using memoryview
data = bytearray(b"A"*10**6)
mv = memoryview(data)

# with memoryview
mv_slice = mv[100:100000] # No copy made
byte_slice = data[100:100000] # Creates a new copy

print(f"Size with memoryview: {sys.getsizeof(mv_slice)} bytes")
print(f"Size without memoryview: {sys.getsizeof(byte_slice)} bytes")
