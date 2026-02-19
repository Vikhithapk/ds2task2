# Internship Eligibility Checker

cgpa = float(input("Enter your CGPA: "))
year = int(input("Enter your current year of study: "))

# eligibility condition
if cgpa >= 7.0 and year >= 3:
    print("You are eligible for the internship.")
else:
    print("You are NOT eligible for the internship.")
