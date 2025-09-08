import Maths_Utilities as ass

# Arithmetic
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum:", ass.add(a, b))
print("Subtraction:", ass.subtract(a, b))
print("Product:", ass.multiply(a, b))
print("Quotient:", ass.divide(a, b))


# Trig
x = float(input("Enter angle in radians for trigonometry: "))
print("Sine:", ass.sine(x))
print("Cosine:", ass.cosine(x))
print("Tangent:", ass.tangent(x))