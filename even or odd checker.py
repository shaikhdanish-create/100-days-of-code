# Take number input from user
number_to_check = int(input("What is the number you want to check? "))        

# Check if number is divisible by 2
if number_to_check % 2 == 0:
    print("Even")   # If remainder is 0 → Even number
else:
    print("odd")    # Otherwise → Odd number
