list =[1,2,3,4,5,6,7,8,9,10,"hello","world"]
for el in list:
    print(el)

tup =(1,2,3,4,5,6,"this is tuple")
for val in tup:
    print(val)


# it searches each element or letter 
# string ="this is a string."
# for ele in string:
#     if ele== "a":
#         print("Found")
#     else:
#         print("NOT Found")

# It searches each word if you use .split()
t="word by word the string is searched"
for index ,word in enumerate(t.split()):
    if word=="searched":
        print(f"found at index : {index}")
    