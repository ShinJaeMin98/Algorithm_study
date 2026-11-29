import sys
from collections import deque

input = sys.stdin.readline

m, n = map(int, input().split())
box = [list(map(int, input().split())) for _ in range(n)]

# 상, 하, 좌, 우
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

queue = deque()

# 처음부터 익은 토마토를 모두 큐에 넣기
for r in range(n):
    for c in range(m):
        if box[r][c] == 1:
            queue.append((r, c))

# 아직 익지 않은 토마토에 익은 날짜 기록하기
while queue:
    r, c = queue.popleft()

    for i in range(4):
        nr = r + dx[i]
        nc = c + dy[i]

        if not (0 <= nr < n and 0 <= nc < m):
            continue
        if box[nr][nc] != 0:
            continue

        # 큐에 넣기 전에 값을 바꿔 중복 방문을 막기
        box[nr][nc] = box[r][c] + 1
        queue.append((nr, nc))

# 안 익은 토마토가 남았는지 확인하고 결과 출력
if any(0 in row for row in box):
    print(-1)
else:
    print(max(map(max, box)) - 1)