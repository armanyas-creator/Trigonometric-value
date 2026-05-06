import math

angle_in_degrees = float(input("Enter an angle in degrees: "))

# 2. Convert degrees to radians
angle_in_radians = math.radians(angle_in_degrees)

# 3. Calculate values
sin_value = math.sin(angle_in_radians)
cos_value = math.cos(angle_in_radians)
tan_value = math.tan(angle_in_radians)

# 4. Display results
print(f"Sin: {sin_value:.4f}")
print(f"Cos: {cos_value:.4f}")
print(f"Tan: {tan_value:.4f}")
