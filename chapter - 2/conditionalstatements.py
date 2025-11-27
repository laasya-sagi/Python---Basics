light =input("enter the colour:")
if(light=="green"):
    print("go")
elif(light=="yellow"):
    print("look")
elif(light=="red"):
    print("stop")
else:
    print("broken")

print ("end of code")

#only if statements
age=5
if(age<10):
    print("less than 10") # true , as it is less tha 10
if(age<20):
    print("less than 20") # true, as i wrote two if statements and it goes through all the statements and print all possible answers.
        #  output:less than 10
        #         less than 20

# if and ifelse 
age=8
if(age<10):
    print("less than 10") # true , as it is less tha 10 , and it does not go to the next line as elif is used.
elif(age<20):
    print("less than 20")
    # output: less than 10

# exmaple:

marks=int(input("Enter the marks:"))
if(marks>=90):
    print("Grade:A")
elif(90>marks>=80):
    print("Grade:B")
elif(80>marks>=70):
    print("Grade:C")
else:
    print("Grade:D")

# other way of writing up code.
marks=int(input("Enter the marks:"))
if(marks>=90):
    Grade="A"
elif(marks>=80 and marks<90):
    Grade="B"
elif(marks>=70 and marks<80):
     Grade="C"
else:
     Grade="D"

print("The Grade of the student is:",Grade)

# Nesting
age = 10
if(age>=18):
    if(age>=80):
        print("CANNOT Drive")
    else:
        print("CAN Drive")
else:
    print("NOT Elligible")

