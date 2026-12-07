import sys
input = sys.stdin.readline

n, m = map(int, input().split())
r, c, d = map(int, input().split())

graph = [list(map(int, input().split())) for _ in range(n)]

# 상 우 하 좌
dx = [-1, 0, 1, 0]
dy = [0, 1, 0, -1]

answer = 0

while True:
    # 현재 위치 청소
    if graph[r][c] == 0:
        graph[r][c] = 2
        answer += 1

    # 주변 4칸 확인
    cleaned = False
    for _ in range(4):
        # 반시계 방향으로 90도 회전
        d = (d + 3) % 4

        nx = r + dx[d]
        ny = c + dy[d]

        # 청소하지 않은 빈칸이 있다면 전진
        if graph[nx][ny] == 0:
            r, c = nx, ny
            cleaned = True
            break

    # 네 방향 모두 청소되어 있거나 벽인 경우
    if not cleaned:
        # 후진
        back_d = (d + 2) % 4

        nr = r + dx[back_d]
        nc = c + dy[back_d]

        # 후진할 곳이 벽이면 종료
        if graph[nr][nc] == 1:
            break

        r, c = nr, nc

print(answer)
