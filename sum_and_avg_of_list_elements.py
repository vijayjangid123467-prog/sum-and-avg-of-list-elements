n=int(input("Enter no. of element in list:"))
list=[]
sum=0
for i in range(1,n+1):
    x=int(input("Enter element:"))
    list.append(x)
    sum +=x
    avg=sum/n
print(list)
print("Sum of list element:",sum)
print("Avg of list element:",avg)