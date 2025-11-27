# #lists
# marks=[22.3,45.6,12.4,78.2,92.4,68.3]
# print(marks)
# print(type(marks))
# print(len(marks))
# print("1st index=",marks[0],"and","2nd index=",marks[1])    

# student = ["karan",21,5.1,"Delhi"]
# print(student)
# print(type(student))
# print(len(student))
# student[4]=78
# print(student[4]) # error , it can wbe changed within the range.
# print(student)

#slicing
# m1=[34,56,78,90,23,45]
# print(len(m1))
# print(m1[1:4])
# print(m1[1:])
# print(m1[:3])
# print(m1[-4:-1])


#list methods
# l=[3,1,2]
# l.append(4)
# print(l)
# l.sort()
# print(l)
# l.reverse()
# print(l)
# l.sort(reverse=True)
# print(l)
# l.append(5)
# print(l)
# l.insert(2,"hello")
# print(l)


# we we use print(l.append(4)) , it will cange but doesnot return anything.
# so we shound use one more print(l) statement , as append doesnt return anything.
# l=[3,1,2]
# print(l.append(4)) # none is printed as append or any method doesnt return any value
# print(l.sort()) # same
# print(l)

# m=['hell','app','ctt',2,'yee',4]
# m.sort()
# print(m) # error because it doest support int and str together.

# remove and pop
l2=[2,1,3,4,1]
l2.remove(1)
# l2.pop(3)
print(l2)

