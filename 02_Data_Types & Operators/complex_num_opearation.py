import cmath

x=complex(2,3)
y=complex(3,4)

#addition
add=x+y

print(
    f"addition is {add}\nreal {add.real}\nimag {add.imag}\n"
    f"sqrt is {cmath.sqrt(add)}\nphase is {cmath.phase(add)}\npolar {cmath.polar(add)}\n"  
    f"conjugate is {add.conjugate()}"  
      )

#subtraction 
sub=x-y

print("sub is ",sub)

#multiplication

mul=x*y

print("multiplication is ",mul)


#division 

div=x/y

print("division is ",div)

