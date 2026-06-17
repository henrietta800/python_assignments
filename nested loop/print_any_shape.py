import pandas

name = input("Enter your name: ")
print("Welcome", name, "😊")

print("""
1. Left Triangle
2. Right Triangle
3. Inverted Left Triangle
4. Inverted Right Triangle
5. Diamond
6. Pyramid
7. Inverted Pyramid
8. Hour Glass
""")

choice = int(input("Enter shape number: "))
n = int(input("Enter number of rows: "))

print("\nOUTPUT:\n") 
# 1. LEFT TRIANGLE
if choice == 1:
    for i in range(n):
        for j in range(i + 1):
            print("#", end="")
        print()

# 2. RIGHT TRIANGLE
elif choice == 2:
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end="")
        for j in range(i + 1):
            print("#", end="")
        print()

# 3. INVERTED LEFT TRIANGLE
elif choice == 3:
    for i in range(n, 0, -1):
        for j in range(i):
            print("#", end="")
        print()

# 4. INVERTED RIGHT TRIANGLE
elif choice == 4:
    for i in range(n):
        for j in range(i):
            print(" ", end="")
        for j in range(n - i):
            print("#", end="")
        print()

# 5. DIAMOND
elif choice == 5:
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end="")
        for j in range(2 * i + 1):
            print("#", end="")
        print()

    for i in range(n - 2, -1, -1):
        for j in range(n - i - 1):
            print(" ", end="")
        for j in range(2 * i + 1):
            print("#", end="")
        print()

# 6. PYRAMID
elif choice == 6:
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end="")
        for j in range(2 * i + 1):
            print("#", end="")
        print()

# 7. INVERTED PYRAMID
elif choice == 7:
    for i in range(n, 0, -1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("#", end="")
        print()

# 8. HOUR GLASS
elif choice == 8:
    # top half
    for i in range(n):
        for j in range(i):
            print(" ", end="")
        for j in range(n - i):
            print("# ", end="")
        print()

    # bottom half
    for i in range(n - 2, -1, -1):
        for j in range(i):
            print(" ", end="")
        for j in range(n - i):
            print("# ", end="")
        print()

else:
    print("Invalid choice ❌")