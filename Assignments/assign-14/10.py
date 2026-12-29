large=lambda a,b,c: a if(a>=b and a>=c) else (b if b>=c else c)

def main():
    print("Enter 3 no.s to know the largest one : ")
    a=int(input("Enter 1st no. : "))
    b=int(input("Enter 2nd no. : "))
    c=int(input("Enter 3rd no. : "))
    max=large(a,b,c)
    print(max," is the largest one..")

if __name__=="__main__":
    main()