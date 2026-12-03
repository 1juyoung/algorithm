def can(lst, start, length):
    if length == 1:
        return 1

    num = length // 3

    for i in range(num):
        lst[start + num + i] = ' '

    can(lst, start, num)

    can(lst, start + num + num, num)
    
import sys
    
nums = list(map(int, sys.stdin.read().split()))

for idx, i in enumerate(nums):
    w = '-'

    lst = []

    answer = ''

    answer = w * (3 ** i)

    lst = list(answer)

    can(lst, 0, len(lst))

    print("".join(lst))