def fabonacci(num):
    a , b=0 , 1
    for i in range(num):
        print(a, end=" ")
        a, b, c=b, a+b, a
n = int(input("Enter number of terms : "))
fabonacci(n)
        
    