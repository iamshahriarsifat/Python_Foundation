#Like 2D array 
#List in List 

matrix= [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

list_2d=[
    [1,1,1]
    ,[1,1,1]
    ,[1,1,1]

]

print(matrix)

print(matrix*2) #repeat 2 time 

print(matrix+list_2d)   #added  not mathematical but its .append()

print(matrix[1][2])
matrix[1][2]=9032
print(matrix[1][2])
print(matrix)