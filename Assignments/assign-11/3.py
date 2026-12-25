def sum(no):
    sum=0
    while(no>0):
        sum+=no%10
        no=no//10
    print(sum)
    
sum(123)


