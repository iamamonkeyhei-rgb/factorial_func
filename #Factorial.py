#Factorial

def fac(n):
    """This is a recursive function to calculate factorial"""

    if n < 0:
        print("Please give a positive number")
    elif n == 0 or n == 1:
        return 1
    
    else:
        return n*fac(n-1)

n = int(input("Enter the base number"))

print("The factorial of", n, "is", fac(n))