while True:
    try:
        k = int(input("Enter a number (k): "))
        if k <= 0:
            print("k should be a positive integer. Try again.")
            continue
        break
    except ValueError:
        print("You should enter a positive integer. Try again.")

while True:
    try:
        parking_place = int(input("Enter parking place number: "))
        if parking_place <= 0:
            print("The parking place number must be a positive integer. Try again.")
            continue
        break
    except ValueError:
        print("You should enter a positive integer. Try again.")

# Check if it is a charging place
if parking_place % k == 0 and parking_place % (k + 1) != 0:
    print("Yes")
else:
    print("No")
