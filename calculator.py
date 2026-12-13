def add(a,b):
    s=a+b
    return(f"addition of {a}+{b}={s}")
def subtract(a,b):
    d=a-b
    return(f"difference of {a}-{b}={d}")
def multiply(a,b):
    m=a*b
    return(f"multiplication of {a}*{b}={m}")
def divide(a,b):
    if (b==0):
        return("cannot divide by zero")
    else:
        d=a/b
        return(f"division of {a}/{b}={d}")
while True:
    print("n\.....simple calculator.....")
    print("menu")
    print("1.addition")
    print("2.subtraction")
    print("3.multiplication")
    print("4.division")
    print("5.exit")
    ch=int(input("enter the choice"))
    if ch==5:
        print("thankyou")
        break
    if ch in[1,2,3,4]:
        a=float(input("enter first number:"))
        b=float(input("enter second number:"))
        if ch==1:
            print("result:",add(a,b))
        elif ch==2:
            print("result:",subtract(a,b))
        elif ch==3:
            print("result:",multiply(a,b))
        elif ch==4:
            print("result:",divide(a,b))
    else:
        print("invalid choice")                    