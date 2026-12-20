# Name: Shivam Kumar Kunwar
# Roll Number: RU-25-11370
# Unit: 2
# Question Number: 2.2

operations=0
def fib(n):
    if n<2:return n
    return fib(n-1)+fib(n-2)
def factorial(n):return 1 if n<=1 else n*factorial(n-1)
def total(a):return 0 if not a else a[0]+total(a[1:])
def search(a,x,lo=0,hi=None):
    if hi is None:hi=len(a)-1
    if lo>hi:return -1
    mid=(lo+hi)//2
    if a[mid]==x:return mid
    return search(a,x,lo,mid-1) if x<a[mid] else search(a,x,mid+1,hi)
def pipeline(a,discount=0.1):
    clean=list(filter(lambda x:x>=0,a)); evens=list(filter(lambda x:x%2==0,clean))
    print('Clean:',clean,'Evens:',evens,'Discounted:',list(map(lambda x:x*(1-discount),evens)),'Squared:',list(map(lambda x:x*x,evens)))
def run():
    global operations
    while True:
        c=input('1 Fibonacci 2 Factorial 3 Sum 4 Search 5 Pipeline 0 Exit: ')
        if c=='0':break
        try:
            if c in ('1','2'):
                n=int(input('Nonnegative integer: '))
                if not 0<=n<=30:raise ValueError('Use 0-30')
                print([fib(i) for i in range(n)] if c=='1' else factorial(n))
            elif c in ('3','4','5'):
                a=list(map(int,input('Numbers: ').split()))
                if c=='3':print(total(a))
                elif c=='4':print(search(sorted(a),int(input('Target: '))))
                else:pipeline(a,discount=0.1)
            else:continue
            operations+=1
        except ValueError as e:print(e)
    print('Operations:',operations)
run()
