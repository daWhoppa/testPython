# from solution import minDivider
import sys

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def minDivider(n):
    # TODO: Write code here
    min_divisor = n  # Initialize with the number itself``
    for i in range(1, n):
        if min_divisor % i != 0:
            min_divisor = min_divisor * i / gcd(min_divisor, i)
    return int(min_divisor)



# n = int(sys.stdin.readline().strip())
print(minDivider(6))
