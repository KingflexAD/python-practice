def main():
    N = int(input())
    arr = list(map(int, input().split()))
    X = int(input())
    res = sum(arr[X-1::X])
    print(res)
main()