# finding factorial
# def factorial(n):
#     if n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)
    
# print(factorial(6))

#Confirmation of prime number

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(11))

# Find the GCD of two numbers

# def gcd(a,b):
#     while b:
#         a, b = b, a % b
#     return a

# print(gcd(48,18))    


def fibonacci(n):
    sequence = [0,1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence    

print(fibonacci(20))