def prime(no):
    if no<=1:
        print("Not a prime no.")
        return
    for i in range(2,no):
        if((no%i)==0):
            print("Not a prime no. ")
            return
    print("Prime no.")

prime(11)

