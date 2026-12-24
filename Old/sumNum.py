total = 0

while True:
    nums = float(input("Enter a series of numbers: "))

    if nums == 0:
        break

    total += nums
    
print(f"Total number = {total}")