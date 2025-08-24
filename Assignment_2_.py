s = "Hello"
print(s.lower())

s = "here"
print(s.lower())

s = "LOVELY"
print(s.lower())

s = "HeLLo WoRLd"
print(s.swapcase())

def count_case(s):
    upper = 0
    lower = 0
    for c in s:
        if c.isupper():
            upper += 1
        elif c.islower():
            lower += 1
    print(f"Uppercase letters: {upper}")
    print(f"Lowercase letters: {lower}")

text = "EngiNEEr"
count_case(text)


import re

def only_letters(s):
    return re.sub(r'[^A-Za-z]', '', s)

txt = "Data-Driven@2025!"
res = only_letters(txt)
print(res)  


import math

def heron(a, b, c):
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return area


print(heron(3, 4, 5))  


names = ["Ama", "Kwesi Mensah", "Zoe", "Mahama"]
header = "Name".ljust(16) + "| " + "Seat".rjust(4) + " | " + "Tag".center(8)
print(header)
print("-"*len(header))
for i, n in enumerate(names, start=1):
    line = n.ljust(16) + "| " + str(i).rjust(4) + " | " + ("OK").center(8)
    print(line)
    
    
    
    import string

def clean_text(s):
    s = s.strip()
    no_punct = ''.join(ch for ch in s if ch not in string.punctuation)
    no_spaces = no_punct.replace(' ', '')
    return no_spaces

print(clean_text("   Hello, World!   ")) 




import re

def is_palindrome(s):
    t = re.sub(r'[^A-Za-z0-9]', '', s).lower()
    return t == t[::-1]


print(is_palindrome("Never odd or even"))     
print(is_palindrome("Data@2025!"))             
