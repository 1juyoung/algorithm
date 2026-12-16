from collections import deque

n = int(input())

num = deque()

for i in range(1, n + 1):
    num.append(str(i))

while len(num) != 1:
    num.popleft()
    number = num[0]
    num.popleft()
    num.append(number)

print("".join(num))