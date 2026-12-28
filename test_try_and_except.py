try:
    salary = int(input("Enter your salary: "))
    print("Yearly salary:", salary * 12)

except ValueError:
    print("Please enter a valid number!")