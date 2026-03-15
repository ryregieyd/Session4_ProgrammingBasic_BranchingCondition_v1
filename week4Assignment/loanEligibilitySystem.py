w = 40
print("_" * w)
print(f"{'Loan Applicant Form':^40}")
print("_" * w)
name = input("Applicant Name: ")
salary = float(input("Salary: "))
credit_score = float(input("Credit Score: "))
employement = float(input("Employement: "))

minimal_salary = 3000
minimal_credit_score = 650
minimal_employment = 2

points = 0

if salary >= minimal_salary:
    points += 1
    statusSalary = "Yes"
else:
    statusSalary = "No"


if credit_score >= minimal_credit_score:
    points += 1
    statusCredit = "Yes"
else:
    statusCredit = "No"

if employement >= minimal_employment:
    points += 1
    statusEmployement = "Yes"
else:
    statusEmployement = "No"

totalPoint = points

if totalPoint == 3:
    description = "Loan is Approved."
elif totalPoint == 2:
    description = "Loan receives conditional approval."
else:
    description = "Loan is Rejected."


print("_" * w)
print(f"{'- LOAN APPLICATION SUMMARY -':^38}")
print("_" * w )

print(f" { 'Applicant Name':<20} {name:^17} ")
print(f" { 'Salary':<20} ${salary:^17,.2f} ")
print(f" { 'Credit Score':<20} {credit_score:^17,.2f} ")
print(f" { 'Employement':<20} {employement:^17} ")
print("_" * w)

print(f"{' CONDITION CHECK ':^20} {'Yes / No':^17}")
print("_" * w)

print(f" { 'Salary':<20} {statusSalary:^17} ")
print(f" { 'Credit Score':<20} {statusCredit:^17} ")
print(f" { 'Employement':<20} {statusEmployement:^17} ")
print("_" * w)

print(f" { 'Conditions Met':<20} {points:^17} ")
print("-" * w)

print(f" { 'DECISION:':<15} {description:>21} ")
print("_" * w)