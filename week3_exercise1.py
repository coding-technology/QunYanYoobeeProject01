# user input
weight = float(input("Enter weight (kilogram)"))
height = float(input("Enter height (meter) "))

# BMI
bmi = weight / (height ** 2)

if bmi < 18.5:
    category = "Under weight"
elif 18.5 <= bmi <= 24.9:
    category = "Normal weight"
elif 25 <= bmi <= 29.9:
    category = "Over weight"
else:
    category = "Obese"

print(f"Your BMI score is: {bmi:.2f}")
print(f"Interpretation: {category}")
