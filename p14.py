n=int(input("Enter a number:"))
c=" "
for i in range (n,0,-1):
    print(c*(n-i),end="")
    print("* "*i)