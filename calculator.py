print("======SIMPLE CALCULATOR======")
num1=int(input("enter first number"))
num2=int(input("enter second number"))
print("\choose an operator:")
print("1.addition(+)")
print("2.subtraction(-)")
print("3.multiply(*)")
print("4.division(/)")
print("5.power(**)")
print("6.module(%)")

choice=input("enter your choice")
if choice =="1":
    result=num1+num2 
    print("result:",result)
elif choice =="2":
    result=num1-num2 
    print("result:",result)
elif choice =="3":
    result=num1*num2 
    print("result:",result)
elif choice =="4":
    result=num1//num2 
    print("result:",result)
elif choice =="5":
    result=num1**num2 
    print("result:",result)
elif choice =="6":
    result=num1%num2
    print("result:",result)
else:
    print("can not divide by 0")
def cube(a):
    return a**3
def minimum(a,b):
    return min(a,b)
def maximum(a,b):
    return max(a,b)
print("heloo")
