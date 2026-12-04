def star(lst, row, col, length):
    if length == 1:
        return

    x = length // 3

    for i in range(x):
        for j in range(x):
            lst[row + x + i][col + x + j] = " "

    star(lst, row + x + x, col + x + x, x)
    star(lst, row + x + x, col, x)
    star(lst, row + x + x, col + x, x)
    star(lst, row + x, col, x)
    star(lst, row, col + x + x, x)
    star(lst, row + x, col + x + x, x)
    star(lst, row, col + x, x)
    star(lst, row, col, x)

n = int(input())

w = '*'
word = w * n
starLst = []

for i in range(n):
    starLst.append(list(word))

star(starLst, 0, 0, n)

for line in starLst:
    print("".join(line))