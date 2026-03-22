# Q11.Loop Patterns

# Pattern 1 — sum of 1 to 100 using a while loop
total = 0
i = 1
while i <= 100:
    total += i
    i += 1
print("Sum =", total)   # Expected: 5050


# Pattern 2 — print all numbers 1-50 divisible by both 3 AND 5
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print(i, end=" ")   # Expected: 15 30 45


# Pattern 3 — countdown from 20, skip multiples of 4, stop at 0
for i in range(20, 0, -1):   # from 20 down to 1
    if i % 4 == 0:           # skip multiples of 4
        continue
    print(i, end=" ")

# Expected: 20 19 18 17 15 14 13 11 10 9 7 6 5 3 2 1
# (16, 12, 8, 4 are skipped. Stop AT 0, don't print it.)

# Pattern 4 — number pyramid
for row in range(1, 6):          # 5 rows
    for col in range(1, row+1):  # print numbers up to row
        print(col, end=" ")
    print()   # new line after each row

# Expected:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5