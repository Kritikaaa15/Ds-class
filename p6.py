age=int(input("Enter your age:"))
Income=int(input("Enter your monthly income:"))
Credit_score=int(input("Enter your credit score:"))
Existing_loan=int(input("Enter your eisting loan:"))
if age<21 and age>60:
    print("Exceeding age limit")
elif Existing_loan > 500000:
    print("Existing loan amount is more than 5 lakh")
elif Income<=30000:
    print("Low Income")
elif Credit_score>700:
    print("Loan approved")
elif Credit_score<=749 and Credit_score>=650 and Income>50000:
    print("Loan approved")
elif Credit_score<500:
    print("Low credit score")
else:
    print("Loan approved")
    
