a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter a number:"))
def greatest(a,b,c):
    if a>b and a<c:
        return a
    elif b>c:
        return b
    else: return c
print("The largest number is:",greatest(a,b,c))