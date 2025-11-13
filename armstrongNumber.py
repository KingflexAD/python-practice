def isArmstrong():
    num = input("Enter a number: ")
    power = len(num)
    power_sum = sum(int(n) ** power for n in num)

    if int(num) == power_sum:
        print("yes")
    else:
        print("No")

isArmstrong()