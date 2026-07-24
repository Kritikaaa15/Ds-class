def table() :
 recharge=float(input("Enter the recharge amount"))
 final_amount=recharge-2.5
 if final_amount>500.0:
    final_amount+=100.0
    print("Your recharge value is",final_amount)
 elif final_amount<500.0 and  final_amount>=300.0:
    final_amount+=50.0
    print("Your recharge value is",final_amount)
 elif final_amount<300.0 and final_amount>=50.0:
    final_amount+=0.0
    print("Your recharge value is",final_amount)
 elif recharge<50:
    print("invalid")
 else:
    print( final_amount)
table()
table()
    



   