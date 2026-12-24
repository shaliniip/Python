def factorial(no):
    fact=1
    for i in range(1,no+1):
        fact*=i
    return fact
            
res=factorial(5)
print(res)
    