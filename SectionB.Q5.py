# Q5. Personal Details Program

# Collect inputs
name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
fav_language = input("Enter your favourite programming language: ")

# Method 1 – string concatenation
print("Hi, my name is " + name + ". I am " + str(age) + " years old, I live in " + city + 
      ", and my favourite programming language is " + fav_language + ".")

# Method 2 – f-string
print(f"Hi, my name is {name}. I am {age} years old, I live in {city}, "
      f"and my favourite programming language is {fav_language}.")

# Extra outputs
print(f"In 5 years you will be {age + 5} years old.")
print(f"Your name has {len(name)} characters.")