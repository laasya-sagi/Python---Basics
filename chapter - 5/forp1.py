# 1.
# print the elements of the following list using a loop
# n=[1,4,9,16,25,36,49,64,81,100]
n=[1,4,9,16,25,36,49,64,81,100]
for ele in n:
    print(ele)
# print in list
n = [1,4,9,16,25,36,49,64,81,100]
new_n = []
for ele in n:
    new_n.append(ele)
print(new_n)

# 2.
# search for a no x in this tuple using loop.
# p=[1,4,9,16,25,36,49,64,81,100]
# p=(1,4,9,16,25,36,49,64,81,100)
# x=int(input("enter the val:"))
# for index ,ele in enumerate(p ,start=1):
#     if ele==x:
#         print(f"{x} found in index : {index}")
#         break
# else:
#         print("Not Found")
# print("Task completed")

# without using enumerate
p=(1,4,9,16,25,36,49,64,81,100)
x=int(input("enter the val:"))
idx=0
for val in p:
     if x==val:
          print(f"{x} found in idx:{idx}")
          break # stop the loop once found
     idx+=1
else:            
     print("not found")   # runs only if loop completes without break
print("Task completed.")


# using while loop
# p1=(1,4,9,16,25,36,49,64,81,100)
# y=int(input("enter the val:"))
# i=0
# found=False
# while i<len(p1):
#      if y==p1[i]:
#           print(f"{y} found at index {i}")
#           found=True
#           break
#      i+=1
# if not found:
#      print("Not found")

     
