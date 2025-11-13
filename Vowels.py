def VCount(s1):
    vowels = {'a','e','i','o','u'}
    vCount = 0
    cCount = 0

    for char in s1.lower():
        if char in vowels:
            vCount +=1
        else:
            cCount +=1
    print(f"consonants {cCount} , Vowels {vCount}")
s1 = 'whoamiasisisi'

VCount(s1)

