odd=lambda no: True if no%2!=0 else False

def main():
    no=int(input("Enter a no. to know if it is odd or not : "))
    od=odd(no)
    if(od==True):
        print(no," is odd no.")
    else:
        print(no," is not odd no.")   

if __name__=="__main__":
    main()
