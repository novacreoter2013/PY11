print("FLOYD'S TRIANGLE PATTERN")
n = int(input("ENTER THE NUMBER OF ROWS: "))
m = 1 

for i in range(n):
    for j in range(i+1):
        print( m , end=" ")
        m = m + 1
    print()
