print("MIRROR IMAGE OF HALF PYRAMID PATTERN OF STAR (*)")
n = int(input("ENTER THE NUMBER OF ROWS: "))

for i in range(n):

    for j in range(n-i-1):
        print(" ", end=" ")
    for j in range(i+1):
        print("*", end=" ")
    print()

