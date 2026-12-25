def rev(no):
    rev=0
    while(no>0):
        rev=rev*10+(no%10)
        no=no//10
    print(rev)

rev(123)


