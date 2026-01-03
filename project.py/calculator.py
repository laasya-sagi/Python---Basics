def cal_nos(pre_res):
        try:
            inp1=input("Enter the first number (or type ans to use previous result):").lower()
            if inp1=="ans":
                 num_1=pre_res
            else:
                 num_1=float(inp1)
            oper=input("enter the operation((+,-,*,/,^,%):")
            inp2=input("Enter the second number : ").lower()
            num_2=float(inp2)
            if oper=="+":
                result=num_1+num_2
            elif oper=="-":
                result=num_1-num_2
            elif oper=="*":
                result=num_1*num_2
            elif oper=="/":
                if num_2==0:
                    print("Division is not possible with 0.")
                    return pre_res
                else:
                    result=num_1/num_2
            elif oper=="^":
                 result=num_1**num_2
            elif oper=="%":
                 if num_2==0:
                      print("Division is not possible with 0.")
                      return pre_res
                 else: 
                    result=num_1%num_2
            else:
                 print("Invalid operation")
                 return pre_res
            
            print("Result :",result)
            return result
            

        except ValueError:
             print("Invalid ! please enter a number or operation.")
             return pre_res

def show_oper():
     print("Available operations are:\n1.addition/sum: +\n2.difference: -\n3.product: *\n4.division: /\n5.power: ^\n6.modulus: %\n")

# actual code
result=0
show_oper()
while True:
         cal=input("Do you want to perform operation?(y/n):").lower()
         if cal=="y":
              result=cal_nos(result)
         elif cal=="n":
              print("thankyou")
              break
         else:
              print("Invalid text !")
    

