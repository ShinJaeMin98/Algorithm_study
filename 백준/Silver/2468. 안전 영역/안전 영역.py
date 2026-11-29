import sys
from collections import deque

input = sys.stdin.readline

n = int(input())
heights = [list(map(int, input().split())) for _ in range(n)]
max_height = max(map(max, heights))

# 상 하 좌 우
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

def bfs(start_r, start_c, visited, water):
    queue = deque([(start_r, start_c)])
    visited[start_r][start_c] = True
    
    while queue:
        r, c = queue.popleft()
        
        for i in range(4):
            nr = r + dx[i]
            nc = c + dy[i]
            
            # 지도 밖이면 패스
            if not (0 <= nr < n and 0 <= nc < n):
                continue
            # 물에 잠겼거나 이미 방문한 칸이면 패스
            if heights[nr][nc] <= water or visited[nr][nc]:
                continue
                
            visited[nr][nc] = True
            queue.append((nr, nc))
    
answer = 0

# 아무 곳도 잠기지 않는 수위 0부터 확인
for water in range(max_height):
    visited = [[False] * n for _ in range(n)]
    cnt = 0
    
    for r in range(n):
        for c in range(n):
            # 수위보다 높고 아직 방문하지 않은 영역
            if heights[r][c] > water and not visited[r][c]:
                bfs(r, c, visited, water)
                cnt += 1
    answer = max(answer, cnt)
    
print(answer)