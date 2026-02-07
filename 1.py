# main.py
import mathUtils

num = int(input("Enter a number: "))
print(f"Is {num} prime? {mathUtils.isPrime(num)}")
print(f"Factorial of {num}: {mathUtils.factorial(num)}")

a, b = map(int, input("Enter two numbers to find GCD: ").split())
print(f"GCD of {a} and {b}: {mathUtils.gcd(a, b)}")
