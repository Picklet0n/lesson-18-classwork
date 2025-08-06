try:
    num1,num2 = eval(input("Please enter 2 numbers separated by a comma here: "))
    result = num1/num2
    print("The result is ",result)
except ZeroDivisionError as i:
    print(i)
except SyntaxError as e:
    print(e)
except:
    print("Wrong input")
else:
    print("no exceptions")
finally:
    print("This will show no matter what")