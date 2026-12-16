import sys
from collections import deque

input = sys.stdin.readline
n = int(input())

answer = deque()
prt = []

for i in range(n):
    action = input().split()

    if action[0] == 'push':
        answer.append(action[1])
    elif action[0] == 'pop':
        if len(answer) != 0:
            prt.append(answer.popleft())
        else:
            prt.append('-1')
    elif action[0] == 'size':
        prt.append(str(len(answer)))
    elif action[0] == 'empty':
        if len(answer) != 0:
            prt.append('0')
        else:
            prt.append('1')
    elif action[0] == 'front':
        if len(answer) != 0:
            prt.append(answer[0])
        else:
            prt.append('-1')
    else:
        if len(answer) != 0:
            prt.append(answer[-1])
        else:
            prt.append('-1')

print("\n".join(prt))   