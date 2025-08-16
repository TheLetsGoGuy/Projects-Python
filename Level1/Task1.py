def reverse_string(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str
a = "hello"
reverse_a = reverse_string(a)
print(reverse_a)