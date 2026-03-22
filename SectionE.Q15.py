# Q15. Set — Deduplication & Operations

# --- TASK 1: Remove duplicates from exam results ---
scores = [88, 72, 95, 88, 61, 72, 100, 88, 95, 61]

# Convert to set to get unique scores
unique_scores = set(scores)


# Print: total scores submitted, unique scores, highest, lowest
print("Total scores submitted:", len(scores))
print("Unique scores:", unique_scores)
print("Highest score:", max(unique_scores))
print("Lowest score:", min(unique_scores))


# --- TASK 2: Course enrollment analysis ---
python_students = {"alice", "bob", "carol", "dave", "eve"}
django_students = {"carol", "dave", "frank", "grace", "eve"}

# Find and print:

# 1. Students enrolled in BOTH courses
print("Both courses:", python_students & django_students)

# 2. All unique students across both courses
print("All students:", python_students | django_students)

# 3. Students ONLY in Python (not Django)
print("Only Python:", python_students - django_students)

# 4. Students ONLY in Django (not Python)
print("Only Django:", django_students - python_students)

# 5. Is 'alice' in Django?
print("Is 'alice' in Django?", "alice" in django_students)

# 6. Add 'harry' to Python course
python_students.add("harry")
print("After adding harry:", python_students)

# 7. Remove 'bob' safely (discard avoids error if not present)
python_students.discard("bob")
print("After discarding bob:", python_students)