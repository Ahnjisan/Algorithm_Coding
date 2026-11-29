s, N, K, R1, R2, C1, C2 = map(int, input().split())
lo, hi = (N - K) // 2, (N + K) // 2   # 가운데 K칸의 구간 [lo, hi)

def color(r, c):
    for _ in range(s):
        if lo <= r % N < hi and lo <= c % N < hi:
            return '1'
        r //= N
        c //= N
    return '0'

out = []
for r in range(R1, R2 + 1):
    out.append("".join(color(r, c) for c in range(C1, C2 + 1)))
print("\n".join(out))