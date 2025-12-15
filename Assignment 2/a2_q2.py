def palindrome(num):
    return str(num)==str(num)[::-1]
number=int (input("Enter 5 digit number : "))
if palindrome(number):
    print("The number is palindrome.")
else:
    print("Number is not palindrome.")