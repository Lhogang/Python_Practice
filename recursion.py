def calc(n):
    if n == 0:
        return 0
    return calc(n-1) + n
    
sum = calc(10)
print(sum)