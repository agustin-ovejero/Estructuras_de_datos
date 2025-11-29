def sum_ultimo_recu(n):
    if len(n) == 0:
        return 0
    
    if len(n) == 1:
        return n[0]
    
    return n[0] + sum_ultimo_recu(n[(len(n) - 1): ])

print(sum_ultimo_recu([4, 3, 8, 9, 2, 11]))