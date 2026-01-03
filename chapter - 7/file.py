# with open("practice.txt","r") as f:
#     data=f.read()
# new_data=data.replace("java","python")
# print(new_data)

# with open("practice.txt","w") as f:
#     f.write(new_data)

# word="learning"
# with open("practice.txt","r") as f:
#     data=f.read()
#     # if data.find(word) != -1:
#     #     print("found")
#     # else:
#     #     print("not found")
#     if word in data:
#         print("found")
#     else:
#         print("not found")


# def check_for_line():
#     word="learning"
#     data=True 
#     line_no=0 
#     with open("practice.txt","r") as f:
#         while data:
#             data=f.readline()
#             if word in data:
#                 return(line_no)
#             line_no+=1
#     return -1

# print(check_for_line())


count=0
with open("C:\Python\Python---Basics\chapter - 7\demo.txt","r") as f:
    data=f.read()
    num=data.split(",")
    for val in num:
        if(int(val)%2==0):
            count+=1
print(count)
    




        
        
        




