T = int(input())

for t in range(T):
    N = int(input())
    board = [list(input().split()) for _ in range(N)]

    def rotate(arr):
        new_arr = [[0] * N for _ in range(N)]

        for r in range(N):
            for c in range(N):
                new_arr[c][N - 1 - r] = arr[r][c]

        return new_arr

    r90 = rotate(board)
    r180 = rotate(r90)
    r270 = rotate(r180)

    print(f"#{t+1}")
    for i in range(N):
        msg1 = "".join(r90[i])
        msg2 = "".join(r180[i])
        msg3 = "".join(r270[i])
        print(f"{msg1} {msg2} {msg3}")