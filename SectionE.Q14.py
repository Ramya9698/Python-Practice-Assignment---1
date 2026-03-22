# Q14.Tuple vs List — Know the Difference

# Q1. Why can't you do t.append(5) if t is a tuple?
# Answer: A tuple is like a list but immutable — once created, 
        # it cannot be changed (no adding, removing, or modifying items).



# Q2. What is the output of this code and WHY?
t = (10, 20, 30, 20, 10)
print(t.count(20))  # Output: 2 Why: because 20 appears twice
print(t.index(30))  # Output: 2 Why: index of first occurrence of 30
print(max(t))       # Output: 30
print(min(t))       # Output: 10


# Q3. In Django, tuples are used for things like URL patterns.
# Give 2 other real-world examples where you'd use a tuple
# instead of a list:
# Example 1: Geographic coordinates (latitude, longitude) — they should never change once defined

# Example 2: RGB color values (255, 0, 0) — fixed set representing red, immutable by design.



# Q4. Convert this list to a tuple, then try to change the first element.

nums = [1, 2, 3, 4, 5]
t = tuple(nums)
t[0] = 99

# What error do you get?
# TypeError: 'tuple' object does not support item assignment