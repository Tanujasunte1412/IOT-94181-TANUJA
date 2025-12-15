
def fun(n1 = 0, n2 = 0, n3 = 0):
    print(f"n1 = {n1}, n2 = {n2}, n3 = {n3}")
fun(10, 20, 30)
fun(10, 20)     #stores remaining as initial value
fun()       #Stores initial value
fun(n1 = 10, n2 = 20, n3 = 30)      #assigns values
fun(n3=30, n1=10, n2=20)