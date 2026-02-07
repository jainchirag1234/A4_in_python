def recurFactorial(n):
    if n == 0 or n == 1:
        return 1
    return n * recurFactorial(n - 1)

def recurFibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return recurFibonacci(n - 1) + recurFibonacci(n - 2)

def recurSumOfDigits(n):
    if n == 0:
        return 0
    return n % 10 + recurSumOfDigits(n // 10)
