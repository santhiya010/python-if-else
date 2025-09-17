print("----DOSA ORDER----")
print("Small Dosa=30\nMedium Dosa=50\nLarge Dosa=80")
dosa=input("Do You Want Which type of dosa?:")
total_bill=0
if dosa=="small dosa":
    a=30
    masala=input("Add Extra Masala(YES/NO):")
    if masala=="yes" or masala=="YES":
        print("Extra Masala For Small Dosa :20")
        total=a+20
    else:
        print(a)
elif dosa=="medium dosa":
        a=50
        masala=input("Add Extra Masala(YES/NO):")
        if masala=="yes" or masala=="YES":
            print("Extra Masala For medium &large Dosa :40")
            total=a+40
        else:
            print(a)
elif dosa=="large dosa":
       a=80
       masala=input("Add Extra Masala(YES/NO):")
       if masala=="yes" or masala=="YES":
          print("Extra Masala For medium &large Dosa :40")
          total=a+40
       else:
           print(a)
chutney=input("do u want extra chutney(yes/no):")
if chutney=="yes":
    c=10
    print("extra chutney for all dosa:10")
    total_amount=total+c
    print("your total amount:",total_amount)
else:
    print("your total bill",a)

    
    
    
        
        
    
