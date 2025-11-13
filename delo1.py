def findMax(a, N):
    max_sum = -1
    max_index = -1
    for i in range(N):
        row_sum = sum(a[i])
        if row_sum > max_sum:
            max_sum = row_sum
            max_index = i
    print(*a[max_index])
    pass
def main():
    N  = int(input())
    a = []
    for i in range(N):
        arr = list(map(int, input().split()))
        a.append(arr)
    findMax(a, N)

main()        
    
