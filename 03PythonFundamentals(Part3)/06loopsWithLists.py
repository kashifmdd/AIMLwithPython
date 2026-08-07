nums = [1,2,3,5,7,8,9]

n = int(input("Enter a Number: "))
idx = 0

for val in nums:
    if(val==n):
        print(f"{n} found at idx={idx}")
        break
    idx += 1