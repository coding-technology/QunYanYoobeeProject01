# Software Bug Tracking System
# inputs
project_name = input("input project name: ")
bug_id = input("input bug ID: ")
bug_description = input("input bug description: ")
severity_score = int(input("input bug severity score (1–5): "))
fix_hours = float(input("input estimated hours required to fix the bug: "))
hourly_rate = float(input("input developer hourly rate: "))
reproducible = input("Is the bug reproducible? (yes or no): ")

# calculation
fix_cost = fix_hours * hourly_rate
testing_hours = fix_hours * 0.25
total_hours = fix_hours + testing_hours
total_cost = total_hours * hourly_rate

# if checks
is_critical = False
if severity_score >= 4:
    is_critical = True

is_over_eight_hours = False
if fix_hours > 8:
    is_over_eight_hours = True

cost_over_1000 = False
if total_cost > 1000:
    cost_over_1000 = True

is_urgent = False
if is_critical and reproducible == "yes":
    is_urgent = True

# print
print(f"Project Name: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Bug Description: {bug_description}")
print(f"Severity Score: {severity_score}")
print(f"Reproducible: {reproducible}")
print(f"Estimated Fix Hours: {fix_hours:.2f}")
print(f"Testing Hours (25%): {testing_hours:.2f}")
print(f"Total Estimated Hours: {total_hours:.2f}")
print(f"Hourly Rate: ${hourly_rate:.2f}")
print(f"Fix Cost: ${fix_cost:.2f}")
print(f"Total Estimated Cost: ${total_cost:.2f}")
print(f"Is Critical Bug? {is_critical}")
print(f"Fix time > 8 hours? {is_over_eight_hours}")
print(f"Total cost over $1000? {cost_over_1000}")
print(f"Requires Urgent Attention? {is_urgent}")