def palindrome(s):
    s = s.lower().replace(" "," ")
    return s == s[::-1]

original = input("Enter a word: ")

if palindrome(original):
    print("It is a palindrome word.")
else:
    print("It is not a palindrome word.")