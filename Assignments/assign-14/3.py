max=lambda no1,no2:no1 if(no1>no2) else no2

def main():
    print("Enter 2 no. to get maximum no. : ")
    no1=int(input("Enter 1st no. : "))
    no2=int(input("Enter 2nd no. : "))
    mx=max(no1,no2)
    print("Maximum no. is :",mx)

if __name__=="__main__":
    main()
