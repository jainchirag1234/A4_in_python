def isPrime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def factorial(n):
    fact = 1
    for i in range(2, n + 1):
        fact *= i
    return fact

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
