# Sets

# Create a set of 5 elements.
set_1={1,2,3,4,5}
print(set_1)
print(type(set_1))
# Add and remove elements from a set.
set_1.add(99)
print(set_1)
set_1.remove(99)
print(set_1)
# Check if an element exists in a set.


# Convert a list to a set.
lst=[22,33,44]
new_set=set(lst)
print(new_set)
print(type(new_set))
# Perform union, intersection, and difference operations.
a1={2,3,4,5}
a2={5,6,7,8}
un=a1.union(a2)
print(un)
it=a1.intersection(a2)
print(it)
di=a1.difference(a2)
print(di)
# Remove duplicates from list using a set.
l=[22,33,44,55,33]
new_l=set(l)
f_l=list(new_l)
print(l)
print(type(l))
print(f_l)
print(type(f_l))
# Find common elements between two sets.
l1={22,44,55,66,77}
l2={98,44,55,89,25}
f_i=l1.intersection(l2)
print(f_i)
# Convert a set to a tuple.
s={2,3,4,5,6}
t=tuple(s)
print(t,type(t))

# Create a frozenset and print its elements.