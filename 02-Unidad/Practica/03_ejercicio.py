

def sum_list_num(mi_list):
    if type(mi_list) is not list:
        raise ValueError("tiene que ingresar un valor de tipo lista")

    if len(mi_list) == 0:
        return 0

    if len(mi_list) == 1:
        return mi_list[0]


    return mi_list[0] + sum_list_num(mi_list[1: ])


print(sum_list_num([5, 5, 5]))




