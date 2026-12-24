def chkdivi(a):
    if((a%3==0)&(a%5==0)):
        return True
    else:
        return False
    

res=chkdivi(18)
if(res==True):
    print("It is divisible by 3 & 5") 
else:
     print("It is not divisible by 3 & 5")  
        
