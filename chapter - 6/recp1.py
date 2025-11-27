# 1.Write a recursive function to print the sum of first n numbers
def sum_n(n):
    if n==0:
        return 0
    return sum_n(n-1) + n

sum=sum_n(5)
print("sum:",sum)

# 2.write a program to print all elements in a list.
lst=["apple","banana","papaya","orange"]
def lst_ele(list,idx=0):
    if idx==len(list):
        return
    print(list[idx])
    lst_ele(list,idx+1)

lst_ele(lst)
