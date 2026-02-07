import recursionUtils

num = int(input("Enter a number: "))
print(f"Factorial of {num}: {recursionUtils.recurFactorial(num)}")
print(f"{num}th Fibonacci number: {recursionUtils.recurFibonacci(num)}")
print(f"Sum of digits of {num}: {recursionUtils.recurSumOfDigits(num)}")
