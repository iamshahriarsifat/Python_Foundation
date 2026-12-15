#leap Year Program

x=int(input("Enter the year  :  "))

if x % 4 ==0:
    if x%400==0 :
       print("LEAR YEAR!!!")
    elif x%100==0:
       print("NOT LEAP YEAR!!!")
    else:
        print("LEAR YEAR!!!")     
else :
     print("NOT LEAP YEAR!!!")       