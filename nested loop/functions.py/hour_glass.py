#upper part
for i in range(4):
    for j in range(i):
        print(" ", end=" ")
    for k in range(2 * (4 - i) - 1):
        print("*", end=" ")
        print()
#for the lower part
for i in range(1, 4):
    for j in range(4 - i - 1):
        print(" ", end=" ")
        print()

