import sys
sys.setrecursionlimit(10000)
input = sys.stdin.readline

n, m = map(int, input().split())

# 연결 요소의 개수
tree = {}
check = []
count = 0

for i in range(1, n + 1):
    tree[i] = []
    check.append(False)

for j in range(m):
    g, f = map(int, input().split())
    tree[g].append(f)
    tree[f].append(g)
    
def dfs(tree, check, c):
    check[c - 1] = True

    for i in tree[c]:
        if check[i - 1] == False:
            check[i - 1] = True
            dfs(tree, check, i)

for idx, k in enumerate(check):
    if k == False:
        dfs(tree, check, idx + 1)
        count = count + 1
        
            

print(count)