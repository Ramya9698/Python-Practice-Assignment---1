# Q18.Reusability — Function Library

# Write all 5 functions:

# 1. celsius_to_fahrenheit(c)
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
#  ® returns (c * 9/5) + 32


# 2. count_vowels(text) 
def count_vowels(text):
    count = 0
    for char in text:
        if char.lower() in "aeiou":
            count += 1
    return count
# ® returns count of a,e,i,o,u in text


# 3. reverse_string(text) 
def reverse_string(text):
    return text[::-1]
# ® returns text reversed


# 4. is_palindrome(text) 
def is_palindrome(text):
    return text.lower() == text.lower()[::-1]
# ® returns True if text == text reversed


# 5. word_count(sentence) 
def word_count(sentence):
    return len(sentence.split())
# ® returns number of words


# Then call them to produce this output:
# celsius_to_fahrenheit(0) ® 32.0
print("celsius_to_fahrenheit(0) →", celsius_to_fahrenheit(0))       # 32.0

# celsius_to_fahrenheit(100) ® 212.0
print("celsius_to_fahrenheit(100) →", celsius_to_fahrenheit(100))   # 212.0

# count_vowels("Hello World") ® 3
print("count_vowels('Hello World') →", count_vowels("Hello World")) # 3

# reverse_string("python") ® nohtyp
print("reverse_string('python') →", reverse_string("python"))       # nohtyp

# is_palindrome("racecar") ® True
print("is_palindrome('racecar') →", is_palindrome("racecar"))       # True

# is_palindrome("hello") ® False
print("is_palindrome('hello') →", is_palindrome("hello"))           # False

# word_count("I love Python programming") ® 4
print("word_count('I love Python programming') →", word_count("I love Python programming")) # 4


