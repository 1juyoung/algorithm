from collections import deque

def bfs(road, visited, q, row, col):
    s = [[0, -1], [0, 1], [1, 0], [-1, 0]] #[행 열]

    q.append([row, col])
    visited[row][col] = 1

    while len(q) != 0:
        r, c = q.popleft()

        for i in s:
            nr = r + i[0]
            nc = c + i[1]

            if nr >= 0 and nc >= 0 and len(visited) > nr and len(visited[0]) > nc and road[nr][nc] != '0':
                if visited[nr][nc] == 0:
                    q.append([nr, nc])
                    visited[nr][nc] = visited[r][c] + 1

    return visited[-1][-1]

n, m = map(int, input().split())

road = []
visited = []

for i in range(n):
    road.append(input().strip())
    visited.append([])

for j in visited:
    for k in range(m):
        j.append(0)

q = deque()

print(bfs(road, visited, q, 0, 0))