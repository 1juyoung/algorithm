from collections import deque

answer = []
bAnswer= []

def dfs(tree, check, c):
    global answer

    answer.append(c)

    check[c] = True

    for i in tree[c]:
        if check[i] != True:
            dfs(tree, check, i)

def bfs(tree, check, c, q):
    global bAnswer

    q.append(c)
    check[c] = True

    while len(q) != 0:
        n = q.popleft()
        bAnswer.append(n)

        for i in tree[n]:
            if check[i] == False:
                q.append(i)
                # q에 집어 넣은 애들을 방문 표시 하는 이유는
                # 앞으로 얘네를 방문 할 것은 당연하기 때문에 True로 변경하는 것임
                check[i] = True

                
n, m, v = map(int, input().split())
tree = {}
for i in range(1, n + 1):
    tree[i] = []

for j in range(m):
    a, b = map(int, input().split())
    tree[a].append(b)
    tree[b].append(a)

for l in tree:
    tree[l].sort()

check = []
bCheck = []
for k in range(n + 1):
    check.append(False)
    bCheck.append(False)

q = deque()
dfs(tree, check, v)
bfs(tree, bCheck, v, q)

print(" ".join(map(str, answer)))
print(" ".join(map(str, bAnswer)))                