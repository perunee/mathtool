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
    if not isinstance(k, int) or isinstance(k, bool):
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