n = 9  #just odd numbers for symmetry(تقارن)

for i in range(n):
    for j in range(n):
        if i == j or i + j == n - 1:
            print('*', end='')
        else:
            print(' ', end='')
    print()
