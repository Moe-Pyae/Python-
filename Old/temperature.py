heat = True

while heat:
    tem = float(input("Enter your Temperature degree Celsius: "))
    if tem == -999:
        break
    else:
        tem = 90 * tem
        print(f"{tem} degree Fahrenheit")


