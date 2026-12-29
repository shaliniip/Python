divisible=lambda no: True if no%5==0 else False

def main():
    print("Enter a no. to know if it is divisible by 5 or not")
    no=int(input("Enter no. : "))
    div=divisible(no)
    if(div==True):
        print(no," is divisible by 5..")
    else:
        print(no," is not divisible by 5")

if __name__=="__main__":
    main()