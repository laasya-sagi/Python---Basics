# 21.	Print an inverted right-angled triangle of *.
n=int(input("enter:"))
for i in range(n,0,-1):
    for j in range(i):
        print("*", end=" ")
    print()
# 22.	Print a pyramid of *.
n=int(input("enter:"))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
    print()
# 23.	Print an inverted pyramid of *.
n=int(input("enter:"))
for i in range(n,0,-1):
    for j in range(n-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
    print()
# 24.	Print a diamond pattern using *.
n=int(input("enter:"))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
    print()
    # reverse
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
    print()
# 25.	Print a number triangle (1 on first row, 1 2 on second, …).
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j , end=" ")
    print()

# 26.	Print a multiplication table in a grid (nested loops).
# 27.	Print a checkerboard pattern (like a chessboard) with * and space.
# 28.	Print Floyd’s triangle.
# 29.	Print Pascal’s triangle.
# 30.	Print all prime numbers up to n
