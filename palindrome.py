def palindrome(n):
    s = str(n)
    res = ''
    for i in s:
        res = res + i
    if s == res:
        return True
    return False
    
print(palindrome(151))