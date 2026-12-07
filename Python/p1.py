n=int(input("Enter a range"))

prime=[]
num=2


def Prime():
    global num
    while len(prime)<n:
        count=0

        for i in range(2,num):
            if(num%i==0):
                count+=1
                break

        if(count==0):
            prime.append(num)

        num+=1

Prime()

sum=0

for i in range(0,len(prime)):
    sum+=prime[i]

print("Prime numbers are ",prime)
print("Sum is ", sum)

