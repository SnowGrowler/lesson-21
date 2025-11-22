#1
def sum(n):
    return n*(n+1)/2
sum(5)
#Space complexity: theta(1)

#2

def arraysum(a):
    sum=0
    for i in a:
        sum=sum+1

    return(sum)

a=[12, 3, 4, 15]
arraysum(a)

#Space complexity: theta(n)

def summ(n):
    if(n<=0):
        return False
    return n+ summ(n-1)
summ(5)
#Space complexity: theta(n)