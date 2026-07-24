
for i in range (100,1000):
        for j in range(2,i):
         if i%j==0:
          lowest=0
          lowest+=1
         if lowest==0:
          print("Smallest 3 digit prime number is",i)
          break
for i in range(999,99,-1):
        for j in range(2,i):
         if i%j==0:
                 high=0
                 high+=1
        if high==0:
                print("Largest 3 digit number is",i)
        break
         
    