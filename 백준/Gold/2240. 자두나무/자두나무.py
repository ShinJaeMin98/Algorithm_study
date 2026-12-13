import sys
input = sys.stdin.readline

T, W = map(int, input().split())

dp = [[-1] * (W + 1) for _ in range(T + 1)]
dp[0][0] = 0

for time in range(1, T + 1):
    falling_tree = int(input())

    # 매초 최대 한 번 이동하는 경우만 고려
    for moves in range(min(time, W) + 1):
        # 이번 초에 그대로 있었다면 이전 초에도 moves번 이동한 상태
        best = dp[time - 1][moves]

        # 이번 초에 이동했다면 이전 초에는 moves - 1번 이동한 상태
        if moves > 0:
            best = max(best, dp[time - 1][moves - 1])

        # 1번 나무에서 시작하므로 짝수 번 이동하면 1번, 홀수면 2번
        current_tree = 1 + moves % 2

        # 현재 위치에 자두가 떨어졌을 때만 1개 추가
        if current_tree == falling_tree:
            best += 1

        dp[time][moves] = best

# 최대 W번까지 움직일 수 있으므로 모든 이동 횟수 중 최댓값 출력
print(max(dp[T]))