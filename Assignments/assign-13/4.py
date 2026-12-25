def bin(no):
    if no == 0:
        return "0"
    
    binary_str = ""
    while no > 0:
        remainder = no % 2
        binary_str = str(remainder) + binary_str
        no = no // 2
        
    return binary_str

res=bin(2)
print(res)