import stringUtils

import utils.transport
import utils.session
s = input("Enter a string: ")
print(f"Reversed String: {stringUtils.reverseString(s)}")
print(f"Is palindrome? {stringUtils.isPalindrome(s)}")
print(f"Number of vowels: {stringUtils.countVowels(s)}")
