# Q13. List — Shopping Cart

cart = ["milk", "bread", "eggs"]
print("Initial cart:", cart)

# 1. Add 'butter' to the end
cart.append("butter")
print("After adding butter:", cart)

# 2. Add 'juice' at position 1 (index 1)
cart.insert(1, "juice")
print("After inserting juice at index 1:", cart)

# 3. Remove "bread" by value
cart.remove("bread")
print("After removing bread:", cart)

# 4. Print how many items are in the cart
print("Number of items in cart:", len(cart))

# 5. Sort the cart alphabetically and print
cart.sort()
print("Sorted cart:", cart)

# 6. Print the LAST item without using index -1 (use len())
print("Last item:", cart[len(cart) - 1])

# 7. Check if "eggs" is in cart → print True/False
print("Is 'eggs' in cart?", "eggs" in cart)

# 8. Pop the last item and print what was removed
removed_item = cart.pop()
print("Removed item:", removed_item)

# 9. Print the final cart
print("Final cart:", cart)