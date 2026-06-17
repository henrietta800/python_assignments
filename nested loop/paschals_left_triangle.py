#paschal's left
# Upper part
for i in range(4):
    for j in range(i + 1):
        print("*", end=" ")
    print()
# Lower part
for i in range(4 - 1):
    for j in range(4 - i - 1):
        print("*", end=" ")
    print()
