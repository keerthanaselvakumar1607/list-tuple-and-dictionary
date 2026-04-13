print("MATRIX")
r1=int(input("Enter  no.of rows: "))
c1=int(input("Enter  no.of columns: "))
a=[]
print("enter elements:")
for i in range(r1):
    r=[]
    for j in range(c1):
        value=int(input())
        r.append(value)
    a.append(r)
print("MATRIX 2")
r2=int(input("Enter  no.of rows: "))
c2=int(input("Enter  no.of columns: "))
b=[]
if c1!=r2:
    print("matrix multiplication is failed")
else:
    mul=[]
    for i in range(r1):
        r=[]
        for j in range(c2):
            value=int(input())
            r.append(value)
            b.append(value)
        for i in range(r1):
            r=[]
            for j in range(c2):
                s=0
                for k in range(c1):
                    s=s+a[i][k]*b[k][j]
                r.append(s)
            mul.append(r)
for i in range(r1):
    for j in range(c2):
        print(mul[i][j],end=" ")
    print()
