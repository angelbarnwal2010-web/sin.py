import math

angle = float(input("Enter the angle in degrees: "))

radian = math.radians(angle)

sin_value = math.sin(radian)
cos_value = math.cos(radian)
tan_value = math.tan(radian)

print("Sin(", angle, ") =", sin_value)
print("Cos(", angle, ") =", cos_value)
print("Tan(", angle, ") =", tan_value)
