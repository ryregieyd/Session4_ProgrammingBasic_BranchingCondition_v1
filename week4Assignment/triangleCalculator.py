a = float(input("First  Triangle: "))
b = float(input("Second Triangle: "))
c = float(input("Third  Triangle: "))

if a == b == c:
    triangle_type = "Equilateral triangle"
    description = "all three sides are equal"
elif (a == b) or (b == c) or (a == c):
    triangle_type = "Isosceles triangle"
    description = "two sides are equal"
else:
    triangle_type = "Scalene triangle"
    description = "All sides are different"

print("_" * 30, "\n")
print(f"Triangle Type : {triangle_type}")
print(f"Description : {description}")
print("_" * 30)