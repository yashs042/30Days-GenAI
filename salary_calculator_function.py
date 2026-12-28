def salary_calculator(monthly_salary):
    return monthly_salary*12

result = salary_calculator(int(input("enter month sal: ")))
print("Yearly salary:", result)