import random

def partion(array,left,right,rng):
    q = rng.randint(left,right)
    array[q], array[right] = array[right], array[q]
    gr = array[right]
    i = left
    for j in range(left,right):
        if array[j] <= gr:
            array[i],array[j] = array[j], array[i]
            i+=1
    array[i],array[right] = array[right], array[i]
    return i

def stats(array,k,seed = None):
    try:
        k = int(k)
    except ValueError:
        raise ValueError("k должно быть целым числом")
    if k < 1 or k > len(array):
        raise ValueError(f"k должно быть от 1 до {len(array)}")
    rng = random.Random(seed)
    return searh(array, 0, len(array)-1,k-1,rng)

def searh(array,left,right,target,rng):
    if left == right: return array[left]
    p = partion(array,left,right,rng)
    if target == p: return array[p]
    if target < p:
        return searh(array,left,p-1,target,rng)
    else:
        return searh(array, p+1, right, target,rng)

def statrs(array,k,seed = None):
    try:
        k = int(k)
    except ValueError:
        raise ValueError("k должно быть целым числом")
    if k < 1 or k > len(array):
        raise ValueError(f"k должно быть от 1 до {len(array)}")
    rng = random.Random(seed)
    target = k-1
    left = 0
    right = len(array) - 1
    while left < right:
        p = partion(array,left,right,rng)
        if target == p: return array[p]
        if target < p: right = p-1
        else:          left  = p+1
    return array[left]
# функция статистика(массив, k, seed = нет):
#     проверить k; при нарушении условий вызвать ValueError
#     rng = новый генератор с начальным значением seed
#     цель = k - 1
#     левая = 0; правая = длина массива - 1
#     пока левая < правая:
#         p = разбиение(массив, левая, правая, rng)
#         если цель == p: вернуть массив[p]
#         если цель < p: правая = p - 1
#         иначе:        левая = p + 1
#     вернуть массив[левая]
