# stringUtils.py

def reverseString(s):
    """Reverses a string."""
    return s[::-1]

def isPalindrome(s):
    """Checks if a string is a palindrome."""
    return s == s[::-1]

def countVowels(s):
    """Counts the number of vowels in a string."""
    return sum(1 for char in s.lower() if char in "aeiou")
