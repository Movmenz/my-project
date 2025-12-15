#Hallo guys
#today I well create calculator by [python]
print("|welcome to my calculator|\n")
print("----------------------\n")
NUM1=float(input('Enter FRI Number : '))
oper= input('choose your operation(+,-,*,/,%) :')
NUM2=float(input('Enter SEC Number : '))

if oper=="+":
    result=NUM1+NUM2
    print(NUM1,"+",NUM2,"=",result)

elif oper=="-":
    result=NUM1-NUM2
    print(NUM1,"-",NUM2,"=",result)

elif oper=="*":
    result=NUM1*NUM2
    print(NUM1,"*",NUM2,"=",result)

elif oper=="/":
    if NUM2!=0:
        result=NUM1/NUM2
        print(NUM1,"/",NUM2,"=",result)
    else:
         print("error")

elif oper=="%":
    result=NUM1%NUM2
    print(NUM1,"%",NUM2,"=",result)
else:
    print("error")