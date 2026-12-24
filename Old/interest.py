deposit =float(input("Enter the amount to deposit: "))
interest_rate =0.13
duration = int(input("Enter the duration in years: "))

if duration >= 1:
    interest_rate = 0.05
elif duration >= 2:
    interest_rate = 0.07
elif duration >= 3:
    interest_rate = 0.10

interest = deposit * interest_rate * duration/12

final_amount = deposit + interest
print(f"Your will get {final_amount} after {duration} years")