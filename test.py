from calc.arrays import get_array
from calc.sorting import *
from mathtool import get_time

arr = get_array("selection.txt")
for func in METHODS:
    get_time(METHODS[func],arr,False,func)