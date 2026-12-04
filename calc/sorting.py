from calc.arrays import MAX_VALUE, MIN_VALUE




def poryadok(a,b,desc):
    if desc: return a < b
    else: return a > b 

def earlier(a,b,desc):
    if desc: return a > b
    else: return a < b
    
def bubble(array,desc = False):
    n = len(array)
    for i in range(0, n - 2 +1):
        obmen = False
        for j in range(0, n - 2 - i +1):
            if poryadok(array[j] , array[j+1] , desc ):
                array[j], array[j+1] = array[j+1], array[j]
                
                obmen = True
        if obmen == False :
            break

def selection(array, desc = False):
    n = len(array)
    for i in range(0, n - 2 + 1):
        best = i
        for j in range(i + 1, n - 1 + 1):
            if poryadok(array[best],array[j],desc):
                best = j
        array[i],array[best] = array[best], array[i]

def insertion(array, desc = False):
    n = len(array)
    for i in range(1, n - 1 + 1):
            now = array[i]
            j = i 
            while (j > 0) and poryadok(array[j-1], now, desc):
                array[j] = array[j-1]
                j-=1
            array[j] = now

def counting(array, desc = False, min = MIN_VALUE, max = MAX_VALUE):
    count = [0]* (max - min + 1)
    for i in array:
        try:
            count[i - min] +=1
        except:
            print(f"значение {i} вне диавозона {max, min}")
            return 1
    k = 0
    nomer = range(max - min + 1)
    if desc:
        nomer = reversed(nomer)
    for i in nomer:
        for n in range(count[i]):
            array[k] = i + min
            k+=1


def quick(array, desc = False):
    organize(array,0,len(array)-1,desc)
def organize(arr,left,right,des):
    while left < right:
        op = arr[(left+right)//2]
        i = left 
        j = right
        while i <= j:
            while earlier(arr[i],op,des): i+=1
            while earlier(op,arr[j],des): j-=1
            if i<= j:
                arr[i], arr[j] = arr[j], arr[i]
                i+=1
                j-=1
        if (j - left) < (right - i):
            organize(arr, left, j, des)
            left = i
        else:
            organize(arr, i, right, des)
            right = j 

def merge(array, desc = False):
    organize_merge(array,0,len(array)-1,desc)
def organize_merge(arr,left,righ,desc):
    if left >= righ: return 
    mid = (left+righ)//2
    organize_merge(arr,left,mid,desc)
    organize_merge(arr,mid+1,righ,desc)
    mergee(arr,left,mid,righ,desc)
def mergee(arr,left,mid,righ,desc):
    res = []
    i = left
    j = mid+1
    while (i <= mid and j <= righ):
        if earlier(arr[j],arr[i],desc):
            res.append(arr[j])
            j += 1
        else:
            res.append(arr[i])
            i += 1
    for i in range(i, mid + 1):
        res.append(arr[i])
    for j in range(j, righ + 1):
        res.append(arr[j])
    arr[left:righ+1] = res



def heap(array, desc = False):
    n = len(array)
    for i in range(n//2-1,0-1,-1):
        sift(array,i,n,desc)
    for end in range(n-1,0,-1):
        array[end], array[0] = array[0], array[end]
        sift(array,0,end,desc)

def sift(arr,i,size,desc):
    while True:
        selected = i
        for c in [2*i+1,2*i+2]:
            if c < size:
                if earlier(arr[selected],arr[c],desc):
                    selected = c
        if selected ==i: return
        arr[i], arr[selected] = arr[selected], arr[i]
        i = selected


METHODS = {  #на 30 000 эл
    "bubble": bubble, #44сек
    "selection":selection, #17сек
    "insertion":insertion, #14сек
    "counting":counting, #<1сек
    "quick":quick,
    "merge": merge,
    "heap": heap,
}
