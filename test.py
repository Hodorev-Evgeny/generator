import random


# ПРОСТЕЙШИЕ ПРОИЗВОДНЫЕ
def prost_proizv():
    ret = []
    for k in range(n):
        x = random.randint(1, 10)
        print(f'y(x) = {x}^x')
        ret.append(f'y(x) = {x}^x * ln{x}')
    return ret



# ОТВЕТЫ
def rezylt(otv):
    print('\nОтветы:')
    for k in otv:
        print(k)


n = int(input("Введите кол-во производных, которые вы хотите решить - "))

otv = prost_proizv()
rezylt(otv)