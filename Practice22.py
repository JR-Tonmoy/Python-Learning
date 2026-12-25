""" Series """

n=int (int(input("Enter the last number:")))
sum=0
for x in range(1,n+1,1):
    sum=sum+x
    print(sum)


n=int(input("Enter the last number:"))
sum=0
for x in range(2,n+1,2):
    sum=sum+x
    print(sum)

n=int(input("Enter the last number:"))
sum=1
for x in range(1,n+1,1):
    sum=sum*x
    print(sum)