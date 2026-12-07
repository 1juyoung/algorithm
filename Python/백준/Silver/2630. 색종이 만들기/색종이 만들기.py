count = 0
bCount = 0

def cut(lst, length, row, col):

    global count
    global bCount

    check = lst[row][col]

    for i in range(length):
        for j in range(length):
            if lst[row + i][col + j] != check:
                cut(lst, length//2, row + (length // 2), col)
                cut(lst, length // 2, row, col + (length // 2))
                cut(lst, length // 2, row, col)
                cut(lst, length // 2, row + (length // 2), col + (length // 2))
                return

    if check == '0':
        count += 1
    else:
        bCount += 1
    
    
n = int(input())
lst = []
for i in range(n):
    lst.append(list(input().split()))

cut(lst, n, 0, 0)

print(count)
print(bCount)