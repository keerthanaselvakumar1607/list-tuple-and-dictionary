x=int(input("Enter a number: "))
d={}
for i in range(x):
    n=(input("Enter a name: "))
    m=int(input("Enter a marks: "))
    d[n]=m
while True:
    n=int(input("Enter a number: "))
    m=d.get(n,n-1)
    if m==-1:
        print("Not found information")
    else:
        print(m,end=" ")

