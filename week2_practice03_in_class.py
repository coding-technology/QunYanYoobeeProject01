# input
temp_input = input("Enter temperature value（start with uppercase F or C）: ").strip()

# extract 
prefix = temp_input[0]
num_str = temp_input[1:]
value = float(num_str)

# output by prefix and input
if prefix == 'F':
    result = (value - 32) * 5 / 9
    print(f"{temp_input} Fahrenheit is converted to {result:.2f} Celsius")
elif prefix == 'C':
    result = value * 9 / 5 + 32
    print(f"{temp_input} Celsius is converted to {result:.2f} Fahrenheit")
else:
    print("Invalid input. Please enter the temperature with 'C' or 'F' prefix.")