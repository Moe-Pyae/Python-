# Initialize the total sum to 0
total_sum = 0

print("Enter numbers to sum up. Enter 0 when you are finished.")

# Start a loop that runs continuously until broken
while True:
    # Ask the user for input and convert it to a floating-point number
    user_input = float(input("Enter a number: "))
    
    # Check if the user entered the stop value (0)
    if user_input == 0:
        break  # Exit the loop
        
    # Add the entered number to the total sum
    total_sum += user_input

# Print the final calculated sum
print(f"The total sum of the numbers is: {total_sum}")