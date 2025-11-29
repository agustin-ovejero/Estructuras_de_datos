
def num_mayor(mi_list):
    if type(mi_list) is not list:
        raise ValueError("ingrese una lista")


    if len(mi_list) == 0:
        return 0

    if len(mi_list) == 1:
        return mi_list[0]

    return mi_list[0] if mi_list[0] > num_mayor(mi_list[1: ]) else num_mayor(mi_list[1: ])
print([1, 14, 56, 43, 23, 46, 58, 123, 67])
print(num_mayor([1, 14, 56, 43, 23, 46, 58, 123, 67]))


