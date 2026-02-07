import tempUtils

c = float(input("Enter temperature in Celsius: "))
print(f"{c}C in Fahrenheit: {tempUtils.celsiusToFahrenheit(c)}F")

f = float(input("Enter temperature in Fahrenheit: "))
print(f"{f}F in Celsius: {tempUtils.fahrenheitToCelsius(f)}C")
