# Formatting

a = 5
b = 10
sum = a + b

# formal formatting
print("sum of {} & {} is {}". format(a,b,sum))

# index formatting
print("sum of {1} & {0} is {2}". format(a,b,sum))

# F-string formatting

print(f"sum of {a} & {b} is {sum}")
