# break
#  i=1
# while i<=5:
#     print(i)
#     if i==3:
#         break
#     i+=1
# print("end of the loop , it does not print after three due to break statement.")

# continue
# i=0
# while i<=5:
#     if i==3:
#         i+=1
#         continue
#     print(i)
#     i+=1
# print("it doest not print 3 because we are increase it by 1 (i+=3)when 'i==3' and by continue it stop that iteration and goes to next.")


# print only odd numbers
i=0
while i<=10:
    if i%2==0:
        i+=1
        continue
    print(i)
    i+=1
print("All odd nos are printed.")

# print only even numbers
i=0
while i<=10:
    if i%2!=0:
        i+=1
        continue
    print(i)
    i+=1
print("All even nos are printed.")
