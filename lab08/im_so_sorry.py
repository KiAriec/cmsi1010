def blocks(n):
    if n <= 0:
        return 0
    else:
        return blocks(n - 1) + n

print(blocks(8))
print(blocks(0))
print(blocks(-1))
print(blocks(1))
print(blocks(838852))

def is_palindrome(s):
    """
    Return True if the string s is a palindrome, False otherwise.
    """
    return s == s[::-1]