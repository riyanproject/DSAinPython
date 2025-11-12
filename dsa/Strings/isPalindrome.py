def isPalindrome(s):
    s=s.lower().replace(" ","")
    return s == s[::-1]

s="Madam"
print(isPalindrome(s))
print(isPalindrome("Hello"))
