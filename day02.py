# ask the user for two numbers
num1 = int(input("enter number1:"))
num2 = int(input("enter number2:"))

# caculate sum and product
num_sum = num1 + num2
num_product = num1 * num2
print("hello")

# output the results
print(f"the sum is  {num_sum}")
print(f"the product is  {num_product}")

# string-to-number
print(int("123"))

# BMI = weight (kg) / height (m)²
weight = float(input("enter weight(kg):"))
height = float(input("enter height(m):"))
bmi = weight / (height ** 2)
print(f"bmi is {bmi}")