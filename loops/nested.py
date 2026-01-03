# nested loops

# def: loop inside loop is called nested loop.

# syntax:

# Outer loop:
    #   inner loop :
        #  statements of inner loop to execute. (for one iteration in outerloop ,inner loop iteraters completely)
    # statements of outer loop.

# NOTE: spacing is very imp.

# examples

# 1.
# print numbers 1-3 3 times
# using for nested loop
# for i in range(3):
#     for j in range(1,3+1):    # all iterations are completed and then it goes to outer loop.
#         print(j)
#     print("- - -")

# using while nested loop
# i=1
# while i<4:
#     for j in range(1,4):
#         print(j)
#     print("* * *")
#     i+=1

# 2.
# Print a square of * with size n.
# n=4 → 
# ****
# ****
# ****
# ****
# n=int(input("enter:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print("*" ,end=" ")
#     print()

# 3.
# Print a right-angled triangle of *.
# n=5 →
# *
# **
# ***
# ****
# *****
# n=int(input("enter:"))
# for i in range(1,n+1):
#     for j in range(i):
#         print("*" , end =" ")
#     print()

# print inverted right- angle triangle of *
# n=3
# ***
# **
# *
# n=int(input("enter:"))
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*", end=" ")
#     print()


# 4.
# Print a multiplication table (1 to 10).
# 1 x 1 = 1
# 1 x 2 = 2 ...
# n=5
# i=1
# while i <= 10:
#         print(f"{n} x {i} = {n*i}")
#         i+=1

# 5.
# Print numbers in a grid.
# n=3 →
# 1 2 3
# 1 2 3
# 1 2 3
# n= int(input("enter:"))
# for i in range (1,n+1):
#     for j in range(1,n+1):
#         print(j , end=" ")
#     print()


# 6.
# Print numbers in increasing triangle.
# n=4 →
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# n= int(input("enter:"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j , end =" ")
#     print()

# 7.
# Print Floyd’s triangle.
# n=5 →
# 1
# 2 3
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15
# n= int(input("enter:"))
# num=1
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(num, end =" ")
#         num+=1
#     print()

#8.
# Pyramid of *.
#     *
#    ***
#   *****
#  *******
# n= int(input("enter:"))
# for i in range(1,n+1):
#     for j in range(n-i):        # for spaces
#         print(" " , end="")
#     for k in range(2*i-1):
#         print("*" , end ="")      #odd
#     print()


# 9.
# Inverted pyramid.
# *****
#  ***
#   *
# n=5
# for i in range(n,0,-1):
#     for j in range(n-i):
#         print(" ", end="")
#     for k in range(2*i-1):
#         print("*",end="")
#     print()

# 10.
# Diamond of *.
#     *
#    ***
#   *****
#    ***
#     *
# n=int(input("enter:"))
# for pyramid
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end="")
#     for k in range(2*i-1):
#         print("*", end ="")
#     print()
# # for inverted pyramid
# for i in range(n-1,0,-1):
#     for j in range(n-i):
#         print(" ",end="")
#     for k in range(2*i-1):
#         print("*", end ="")
#     print()
# 11.
# Print all pairs (i, j) for i in 1–3 and j in 1–3.
# (1,1) (1,2) (1,3)
# (2,1) (2,2) (2,3)
# (3,1) (3,2) (3,3)
# for i in range (1,4):
#     for j in range(1,4):
#         print((i,j), end=" ")
#     print()


# Print a checkerboard pattern (n=5).

# # # # # #
#  # # # #
# # # # # #
#  # # # #
# # # # # #


# Generate all 2-digit numbers using digits 1–3.
# 11, 12, 13, 21, 22, 23, 31, 32, 33
# for i in range(1,4):
#     for j in range(1,4):
#         print(f"{i}{j}",end=" ")




