import mymath
while True:
    print("\n.....mymath module.....")
    print("1.factorial")
    print("2.check prime")
    print("3.reverse number")
    print("4.exit")
    chr=int(input("enter your choice:"))
    if (chr==4):
        print("exit")
        break
    if chr in[1,2,3]:
        n=int(input("enter a number:"))
        if(chr==1):
            print("factorial:",mymath.factorial(n))
        elif(chr==2):
            print("prime:",mymath.is_prime(n))
        elif(chr==3):
            print("reverse:",mymath.reverse_number(n))
    else:
        print("invalid choice")                