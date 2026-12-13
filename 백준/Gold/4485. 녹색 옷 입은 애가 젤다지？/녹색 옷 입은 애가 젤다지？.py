import sys
from heapq import heappop, heappush

input = sys.stdin.readline

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def dijkstra(board):
    n = len(board)

    # (r, c)까지 오는 데 잃은 최소 루피 저장
    dist = [[float("inf")] * n for _ in range(n)]

    # 시작 칸에서도 루피를 잃으므로 시작 칸의 비용 포함
    dist[0][0] = board[0][0]
    heap = [(dist[0][0], 0, 0)]  # (누적 비용, 행, 열)

    while heap:
        cost, r, c = heappop(heap)

        # 같은 칸에 더 적은 비용으로 도착한 기록이 있으면 건너뜀
        if cost > dist[r][c]:
            continue

        # 누적 비용이 가장 작은 칸부터 꺼내므로 도착점의 비용 확정
        if r == n - 1 and c == n - 1:
            return cost

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if not (0 <= nr < n and 0 <= nc < n):
                continue

            # 다음 칸에 들어가면서 잃는 루피를 더함
            new_cost = cost + board[nr][nc]

            # 기존 경로보다 루피를 적게 잃는 경우에만 갱신
            if new_cost < dist[nr][nc]:
                dist[nr][nc] = new_cost
                heappush(heap, (new_cost, nr, nc))


problem_number = 1

while True:
    n = int(input())

    # N이 0이면 전체 입력 끝
    if n == 0:
        break

    board = [list(map(int, input().split())) for _ in range(n)]
    answer = dijkstra(board)

    print(f"Problem {problem_number}: {answer}")
    problem_number += 1