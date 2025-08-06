try:
    n = int(input("Please enter a number: "))
    print(n)

except ValueError as i:
    print("Something is wrong")
    print(i)