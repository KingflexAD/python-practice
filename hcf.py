def hcf(a,b):
    mini = min(a,b)
    maxi = 0
    for i in range(1,mini+1):
        if a % i == 0 and b % i == 0:
            maxi = i
    return maxi

print(hcf(9,18))