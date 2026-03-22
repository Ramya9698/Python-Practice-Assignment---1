# Q4. Data Types & type() EASY 4 pts

# Predict the TYPE and VALUE before running:
a = 42                      # type: int     #value: 42
b = 3.14                    # type: float   #value: 3.14
c = "hello"                 # type: str     #value: "hello"
d = True                    # type: bool    #value: True
e = int("99")               # type: int     #value: 99
f = str(100)                # type: str     #value: "100"
g = float("3.5")            # type: float   #value: 3.5
h = int("hello")            # type: NOTYPE  #Value: ValueError
                            #what happens? invalid literal for int() with base 10: 'hello'

# Now run these and check:
print(type(a), a)
print(type(b), b)
print(type(c), c)
print(type(d), d)
print(type(e), e)
print(type(f), f)
print(type(g), g)