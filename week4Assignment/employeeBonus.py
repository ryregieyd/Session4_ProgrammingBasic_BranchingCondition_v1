salary = float(input('Input Your Salary Here: '))
year_service = float(input('Year of Service: '))


bonus25 = 0.25
bonus15 = 0.15
bonus5 = 0.05

if year_service >= 10:
    rate = bonus25
elif year_service >= 5:
    rate = bonus15
elif year_service >= 1:
    rate = bonus5
else:
    rate = 0

totalBonus = (salary * rate) + salary

print("_" * 50, "\n")
print(f"Years of Service   : {year_service}")
print(f"Salary + Bonus     : {totalBonus:,.2f}")
print("_" * 50)