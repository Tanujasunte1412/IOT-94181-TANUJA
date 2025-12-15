def to_binary(num):
    return bin(num)[2:]

number = int(input("Enter a number: "))
print("Binary representation:", to_binary(number))
