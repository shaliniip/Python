multi=lambda a,b: a*b

def main():
    print("Enter 2 no.s to get the multiplication  : ")
    a=no=int(input("Enter 1st no. : "))
    b=no=int(input("Enter 2nd no. : "))
    mul=multi(a,b)
    print("Multiplication is :",mul)

if __name__=="__main__":
    main()