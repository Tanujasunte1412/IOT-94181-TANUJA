def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

start = int(input("Enter start range: "))
end = int(input("Enter end range: "))

print("Prime numbers in range:")
for i in range(start, end + 1):
    if is_prime(i):
        print(i, end=" ")
