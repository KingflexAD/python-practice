# def findDuplicate():
#     a = [1,1,2,2,3,4,5]
#     res = "bla  bal"
#     for i in range(len(a)):
#         if a.count(a[i]) > 1:
#            res = "Duplicate found"
#            break
#     return res
# print(findDuplicate())
            

# a = [1,1,2,2,3,4,5]
# for i in range(len(a)):
#     for j in range(i+1,len(a)):
#         if a[i] == a[j]:
#             print(j)
#             break

#find max consecutive 1s
a = [1,1,0,1,1,1,0,1,1]

count = 0
maxi = 0
n = len(a)

for i in range(n):
    if a[i] == 1:
        count += 1
    else:
        maxi = max(maxi, count)
        count = 0
print(maxi)


# SELECT salary FROM employee
# order by salary desc
# limit 1 offset 2