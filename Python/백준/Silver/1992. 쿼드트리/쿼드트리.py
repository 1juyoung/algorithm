answer = []

def cut(lst, length, row, col):

    global answer

    check = lst[row][col]

    for i in range(length):
        for j in range(length):
            if lst[row + i][col + j] != check:
                length = length // 2
                answer.append('(')
                cut(lst, length, row, col)
                cut(lst, length, row, col + length)
                cut(lst, length, row + length, col)
                cut(lst, length, row + length, col + length)
                answer.append(')')
                return

    answer.append(check)
    
n = int(input())
lst = []

for i in range(n):
    lst.append(input())

cut(lst, n, 0, 0)

print("".join(answer))