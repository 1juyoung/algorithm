mCount = 0
zCount = 0
oCount = 0


def cut(lst, length, row, col):

    global mCount
    global zCount
    global oCount

    check = lst[row][col]

    for i in range(length):
        for j in range(length):
            if lst[row + i][col + j] != check:
                length = length // 3
                cut(lst, length, row, col)
                cut(lst, length, row + length, col)
                cut(lst, length, row + length + length, col)
                cut(lst, length, row + length + length, col + length)
                cut(lst, length, row + length + length, col + length + length)
                cut(lst, length, row, col + length)
                cut(lst, length, row, col + length + length)
                cut(lst, length, row + length, col + length)
                cut(lst, length, row + length, col + length + length)
                return
    if check == '-1':
        mCount += 1
    elif check == '0':
        zCount += 1
    else:
        oCount += 1




n = int(input())
lst = []
for i in range(n):
    lst.append(input().split())

cut(lst, n, 0, 0)

print(mCount)
print(zCount)
print(oCount)