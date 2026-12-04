from calc.arrays import get_array
from calc.sorting import *
from mathtool import get_time

METHODS = {
    "bubble": bubble,
    "selection":selection,
    "insertion":insertion,
    "counting":counting,
    "quick":quick,
    "merge": merge,
    "heap": heap,
}

arr = get_array("calc/small.txt")
for func in METHODS:
    get_time(METHODS[func],arr,False,func)