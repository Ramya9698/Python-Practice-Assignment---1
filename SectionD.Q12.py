# PART A — Trace this code. Write the EXACT output:
for i in range(1, 11):
    if i % 3 == 0:
        continue
    if i == 8:
        break
    print(i, end=' ')
# Output: 1 2 4 5 7


# PART B — Fix the infinite loop (don't change the while condition):
i = 1
while i <= 5:
    print(i)
# something is missing here
    i += 1   # increment is missing


# PART C — Write a program using while..else:
# Ask the user to guess a secret word (hardcode it as 'python').
# Give them 3 attempts. If correct ® break + print 'Correct!'
# If all 3 fail ® else block prints 'The word was: python'
secret = "python"
attempts = 0

while attempts < 3:
    guess = input("Guess the word: ")
    if guess == secret:
        print("Correct!")
        break
    attempts += 1
else:
    print(f"The word was: {secret}")

