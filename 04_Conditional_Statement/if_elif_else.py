#maximum number program
print("Enter three number  : ")
a=int(input())
b=int(input())
c=int(input())
print("the max number is :  ")
if (a>=b and a>=c):
    print(a)
elif(b>=a and b>=c):
    print(b)
else:
    print(c)        