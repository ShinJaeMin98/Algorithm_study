import sys
from collections import deque

input = sys.stdin.readline

n, m = map(int, input().split())
board = [input().strip() for _ in range(n)]

# 상, 하, 좌, 우
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

# 0은 아직 영역 번호가 없는 칸
area_id = [[0] * m for _ in range(n)]
# 영역 번호 1부터 크기를 저장
area_sizes = [0]


def bfs(start_r, start_c, group):
    queue = deque([(start_r, start_c)])
    area_id[start_r][start_c] = group
    size = 1

    while queue:
        r, c = queue.popleft()

        for i in range(4):
            nr = r + dx[i]
            nc = c + dy[i]

            if not (0 <= nr < n and 0 <= nc < m):
                continue
            if board[nr][nc] == '1' or area_id[nr][nc] != 0:
                continue

            # 큐에 넣을 때 영역 번호를 붙여 중복 방문 방지
            area_id[nr][nc] = group
            size += 1
            queue.append((nr, nc))

    return size


# 빈칸마다 영역 번호를 붙이고 영역 크기 저장
for r in range(n):
    for c in range(m):
        if board[r][c] == '0' and area_id[r][c] == 0:
            group = len(area_sizes)
            area_sizes.append(bfs(r, c, group))

# 벽마다 상하좌우에 닿아 있는 영역의 크기 합산
for r in range(n):
    result = []
    for c in range(m):
        if board[r][c] == '0':
            result.append('0')
            continue

        nearby_groups = set()
        # 부순 벽 자체도 포함
        count = 1

        for i in range(4):
            nr = r + dx[i]
            nc = c + dy[i]

            if 0 <= nr < n and 0 <= nc < m:
                group = area_id[nr][nc]

                if group != 0 and group not in nearby_groups:
                    nearby_groups.add(group)
                    count += area_sizes[group]

        result.append(str(count % 10))

    print(''.join(result))