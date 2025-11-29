
def recu_mayor(n):
    if len(n) == 0:
        return 0
    if len(n) == 1:
        return n[0]

    return n[0] if n[0] > recu_mayor(n[1: ]) else recu_mayor(n[1: ])

print(recu_mayor([1, 14, 56, 43]))



