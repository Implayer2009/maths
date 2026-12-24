import time 
time.sleep(1)
print('''Welcome back dev or whoever is using this programm
this is a programm to quickly solve maths questio requiring
calculation''')
print("~"*50)
time.sleep(1)
print('''1-Percentage''')
time.sleep(2)
ty=int(input("Enter number according to your question: "))
while True:
    if ty==1:
        print('''1-% From partial vaule
2- Partial vaulue from %''')
        sub_ty=int(input("Enter 1 or 2: "))
        if sub_ty==1:
            print("You have choosen % From partial vaule!")
            total=float(input("Enter total number: "))
            out=float(input("Enter the selected value: "))
            print("% =>",(out/total)*100)
            print("~"*40)
        elif sub_ty==2:
            print("You have choosen Partial vaulue from %!")
            total=float(input("Enter total number: "))
            per=float(input("Enter the % : "))
            print("partial value= ",(per/100)*total)
            print("~"*40)
        else:
            print('''Invalid entry!
try again!''')
            print("~"*40)
    else:
        print("Invalid entry!")
        break
print('''Thank you for using or opening my program ,
I will probably roll ut future updates stay tuned ''')