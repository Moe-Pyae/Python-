count = int(input("Enter a number to countdown: "))

if count < 0:
    print("Invalid countdown number")
else:
    print("Countdown started...")
    while count > 0:
        print(count)
        count -= 1