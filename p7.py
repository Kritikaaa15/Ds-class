marks=int(input("Enter your marks:"))
passes=0
fails=0
highest=0
lowest=0
i=1
while i<=15:
    if marks>=90:
        passes+=1
    elif marks>75 and marks<=89:
        passes+=1
    elif marks>40 and marks<=74:
        passes+=1
    elif marks<40:
        fails+=1
if marks>highest:
        highest=marks
elif marks<lowest:
        lowest=marks
print("Number of passes:",passes)
print("Number of fails:",fails)     
print("Highest marks:",highest)
print("Lowest marks:",lowest)
        
        
    