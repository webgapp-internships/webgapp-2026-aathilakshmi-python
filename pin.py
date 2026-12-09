correct_pin = "9243"
attempt = 0
max_attempt = 4
while attempt < max_attempt:
    user_name = int(input("Enter your pin"))
    attempt += 1
    if user_name == correct_pin:
     print("valid pin!")
    else:
     remaining = max_attempt - attempt
     print(f"Invalid pin! already too many attempt failed {remaining}")
else:
    print("card is locked")