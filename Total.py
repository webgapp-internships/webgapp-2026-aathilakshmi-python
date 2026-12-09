Total = 20
num = -1
while True:
    num = int(input(f"Enter your number:"))
    if num == 0:
        print(f"Condition is stop")
    elif num == -1 or num >= Total:
        print(f"Exit")
    else:
        for i in range(1, Total + 1):
            if num == i:
                print("Number is found")
                break
        else:
            print(f"Number is not found")
