def firstNon_RepeatingCharacter(s):
    freq = {}  # Dictionary to store frequency of each character
    for char in s:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    for char in s:
        if freq[char] == 1:
            return char

    return None


s = "swiss"
print(firstNon_RepeatingCharacter(s))

#first repeating character code 

def firstRepeatingCharacter(s):
    seen = set()  # To keep track of characters we've seen
    for char in s:
        if char in seen:
            return char  # Found the first repeating character
        seen.add(char)
    return None  # If no character repeats

# Example
s = "swiss"
print(firstRepeatingCharacter(s))