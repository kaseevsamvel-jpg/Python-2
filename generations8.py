

import random

n, m = [int(x) for x in input().split()]
# matrix = [input().split() for _ in range(n)]
matrix = []
for _ in range(n):
    row = [random.randint(1, 10) for _ in range(m)]
    matrix.append(row)
    print(''.join(F'x{x:3d}' for x in matrix[-1]))
    # print (*matrix[-1])

input()
cols = [int(x) - 1 for x in input().split()]

for row in matrix:
    print(' '.join(f'{row[c]:3d}' for c in cols))