import sys
input = sys.stdin.readline

n = int(input())
eggs = [list(map(int, input().split())) for _ in range(n)]
answer = 0


def dfs(index):
    global answer

    # 모든 계란의 차례가 끝나면 깨진 계란 수 카운트
    if index == n:
        broken_count = sum(dur <= 0 for dur, weight in eggs)
        answer = max(answer, broken_count)
        return

    # 손에 든 계란이 이미 깨졌으면 다음 차례
    if eggs[index][0] <= 0:
        dfs(index + 1)
        return

    has_target = False

    for target in range(n):
        # 자기 자신이나 이미 깨진 계란은 칠 수 없음
        if target == index or eggs[target][0] <= 0:
            continue

        has_target = True

        # 두 계란의 내구도가 각각 상대 계란의 무게만큼 줄어듦
        eggs[index][0] -= eggs[target][1]
        eggs[target][0] -= eggs[index][1]

        dfs(index + 1)

        # 같은 차례에서 다른 상대를 시도할 수 있도록 내구도를 복구
        eggs[index][0] += eggs[target][1]
        eggs[target][0] += eggs[index][1]

    # 손에 든 계란은 멀쩡하지만 칠 상대가 없으면 다음 차례
    if not has_target:
        dfs(index + 1)


dfs(0)
print(answer)