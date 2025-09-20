try:
    n1,n2 = eval(input("Enter Two Numbers Separated by A Comma "))
    result = n1 / n2
    print("Result is", result)
except ZeroDivisionError:
    print("Division By zero is Error")
except SyntaxError:
    print("Comma Is Missing. Enter The Number like 1,2")
except:
    print("Wrong Input")
else:
    print("No Exceptions")
finally:
    print("this Will Execute No Matter What")