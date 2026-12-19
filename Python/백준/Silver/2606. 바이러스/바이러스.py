from collections import deque

n = int(input())  # 컴퓨터 수
m = int(input())  # 네트워크 상에서 연결되어있는 컴퓨터 쌍의 수

# 1번 컴퓨터를 통해 웜 바이러스에 걸리게 되는 컴퓨터의 수를 알아내야함

tree = {}
check = []      
answer = []

for i in range(1, n + 1):
    tree[i] = []
    check.append(False)

for j in range(m):
    g, f = map(int, input().split())
    tree[g].append(f)
    tree[f].append(g)
    
def bfs(tree, check, c):
    global answer

    q = deque()

    q.append(c)
    check[c - 1] = True

    while len(q) != 0:

        t = q.popleft()

        for i in tree[t]:
            if check[i - 1] == False:
                check[i - 1] = True
                q.append(i)
                answer.append(i)

bfs(tree, check, 1)
print(len(answer))