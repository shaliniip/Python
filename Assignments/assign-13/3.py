def perfect(no):
    if no<1:
        return False
    sum=0
    for i in range(1,(no//2)+1):
        if(no%i==0):
            sum+=i
    return sum==no
    
res=perfect(28)
if(res==True):
    print("Perfect no.")
else:
    print("Not a perfect no.")


