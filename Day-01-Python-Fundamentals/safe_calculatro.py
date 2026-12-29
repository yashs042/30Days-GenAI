try :
    a = int(input("Enter 1st number : " ))
    b = int(input("Enter 2nd number : "))
    c = a/b
    print(c)
    
except ValueError:
    print("Please enter a proper valid number")

except ZeroDivisionError:
    print("You cannot divide by zero")
    