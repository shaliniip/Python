even=lambda no: True if no%2==0 else False

def main():
    no=int(input("Enter a no. to know if it is even or not : "))
    ev=even(no)
    if(ev==True):
        print(no," is even no.")
    else:
        print(no," is not even no.")   

if __name__=="__main__":
    main()
