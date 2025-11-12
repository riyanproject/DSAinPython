#Two strings are anagrams if they contain the same characters in any order.

def anagrams(str1,str2):
    str1 = str1.lower()
    str2 = str2.lower()
    return sorted(str1) == sorted(str2)

# Example usage
str1 = "Listen"
str2 = "Silent"
print(anagrams(str1, str2))  # Output: True