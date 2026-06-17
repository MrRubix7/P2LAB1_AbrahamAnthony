
 # Your Name: Antony Abraham
 # Date: 17 JUNE 2026
 # Assignment Name: P2LAB1
 # A brief description of the project: Assignment tests students' knowledge of how to write code that performs mathematical calculations and displays information to users

# Instructions:
# Using the radius, which should be given by the user as a float, the program will calculate the diameter, circumference, and area of a circle. 
# It should then display those values. Diameter should be formatted to have one place after the decimal, circumference should have two, and area should have three.

# User provides a value for the radius of a circle. 
radius = float(input("What is the radius of the circle? "))

# Using the radius, the program calculates the diameter, circumference, and area of a circle.
diameter = 2 * radius
circumference = 2 * 3.14159 * radius
area = 3.14159 * radius ** 2

# This section displays the diameter, circumference, and area of the circle to the user. 

print(f"\nThe diameter of the circle is {diameter:.1f}")
print(f"\nThe circumference of the circle is {circumference:.2f}")
print(f"\nThe area of the circle is {area:.3f}")
