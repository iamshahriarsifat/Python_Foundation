str=input("Enter your string  :  ")

status = "Yes! Pallindrome" if (str==str[::-1]) else "Not pallindrome!"

print(f"Stutus   :   {status}")