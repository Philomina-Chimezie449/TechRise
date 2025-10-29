def print_multiplication_table(number,upto=10):
for i in range(1,upto + 1):
print(f"{number}*{i}={number*i}")
print_multiplication_table(7)
print()
print_multiplication_table(3,5)