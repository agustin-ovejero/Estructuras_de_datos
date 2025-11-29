def func_recu(n):
    if n > 10:
        return n
    if n == 10:
        print(n)
        return n
    print(n)
    func_recu(n+1)
print(func_recu(10))
