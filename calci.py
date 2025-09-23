print("1 - addition")
print("2 - subraction")
print("3 - multiply")
print("4 - division")
option=int(input("choose a operation"))
if(option in [1,2,3,4]):
    num1=float(input("enter no 1 :"))
    num2=float(input("enter no 2 :"))
     
    if(option==1):

        result=num1+num2

    elif(option==2):
        result=num1-num2
    elif(option==3):
        result=num1*num2
    elif(option==4):
        result=num1/num2
    print("this is result",result)        
      
else:
    print("invalid operation")

 