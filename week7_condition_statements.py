# ==========================================================
# Week 7 - Working with Condition Statements Assignment
# ==========================================================


# ==========================================================
# STEP 1: Raw mixed employee data list (given in assignment)
# ==========================================================

data = [
    1121, "Jackie Grainger", 22.22,
    1122, "Jignesh Thrakkar", 25.25,
    1127, "Dion Green", 28.75, False,
    24.32, 1132, "Jacob Gerber",
    "Sarah Sanderson", 23.45, 1137, True,
    "Brandon Heck", 1138, 25.84, True,
    1152, "David Toma", 22.65,
    23.75, 1157, "Charles King", False,
    "Jackie Grainger", 1121, 22.22, False,
    22.65, 1152, "David Toma"
]


# ==========================================================
# STEP 2: Create clean lists (no duplicates)
# ==========================================================

employee_numbers = []
employee_names = []
hourly_wages = []


for item in data:
    if isinstance(item, int):
        if item not in employee_numbers:
            employee_numbers.append(item)

    elif isinstance(item, str):
        if item not in employee_names:
            employee_names.append(item)

    elif isinstance(item, float):
        hourly_wages.append(item)


# ==========================================================
# STEP 3: Calculate total hourly rate (benefits = 30%)
# ==========================================================

total_hourly_rate = []

for wage in hourly_wages:
    total = wage * 1.3
    total_hourly_rate.append(total)


# Find max salary and check budget warning
max_rate = max(total_hourly_rate)

if max_rate > 37.30:
    print("WARNING: Salary may be a budget concern.")


# ==========================================================
# STEP 4: Underpaid salaries check
# ==========================================================

underpaid_salaries = []

for rate in total_hourly_rate:
    if 28.15 <= rate <= 30.65:
        underpaid_salaries.append(rate)


# ==========================================================
# STEP 5: Company raise calculations
# ==========================================================

company_raises = []

for wage in hourly_wages:

    if 22 <= wage < 24:
        new_wage = wage * 1.05

    elif 24 <= wage < 26:
        new_wage = wage * 1.04

    elif 26 <= wage < 28:
        new_wage = wage * 1.03

    else:
        new_wage = wage * 1.02

    company_raises.append(new_wage)


# ==========================================================
# STEP 6: Complex condition (4+ truth tests on one line)
# ==========================================================

# Behavior:
# This checks if an employee is:
# - earning more than 24 per hour
# - NOT in the underpaid salary list
# - has a total hourly rate below 40
# - AND their wage exists in the dataset

special_check = [
    rate for rate in total_hourly_rate
    if rate > 24 and rate not in underpaid_salaries and rate < 40 and isinstance(rate, float)
]


# ==========================================================
# STEP 7: OUTPUT RESULTS
# ==========================================================

print("\nEmployee Numbers:")
print(employee_numbers)

print("\nEmployee Names:")
print(employee_names)

print("\nHourly Wages:")
print(hourly_wages)

print("\nTotal Hourly Rate:")
print(total_hourly_rate)

print("\nUnderpaid Salaries:")
print(underpaid_salaries)

print("\nCompany Raises:")
print(company_raises)

print("\nSpecial Condition Results:")
print(special_check)