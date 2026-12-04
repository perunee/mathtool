import sys
from calc import equation, stats, series, integration, sorting, arrays, selection
from cli import build_parser
import time
from calc.arrays import MIN_VALUE,MAX_VALUE, MAX_COUNT

REPORT = [
    ("Количество", len, "d"),
    ("Сумма", stats.summa, ".3f"),
    ("Ср. арифм.", stats.mid, ".3f"),
    ("Сумма кв.", stats.summ_kv, ".3f"),
    ("Ср. кв.", stats.mid_kv, ".3f"),
    ("Дисперсия", stats.dispers, ".3f"),
    ("СКО", stats.sko, ".3f"),
    ("Станд. откл.", stats.st_ot,".3f"),
    ("Наименьшее", stats.minimum, ".3f"),
    ("Наибольшее", stats.maximum, ".3f"),
    ("Положительных", stats.count_pos, "d"),
    ("Отрицательных", stats.count_neg, "d"),
]

def get_time(function, array, descending, func_name):
    start = time.perf_counter()
    res = function(array, descending)
    fin = time.perf_counter()
    func_time = fin - start
    print(f"Функция: {func_name}; время: {func_time: .6f}",file=sys.stderr)
    return res



def main(argv):
    parser = build_parser()
    args = parser.parse_args(sys.argv[1:])
    
    if args.command is None:
        parser.print_help()
        return 0

    try:
        if args.command == "solve":
            return handle_solve(args)
        if args.command == "stats":
            return handle_stats(args)
        if args.command == "series":
            return handle_series(args)
        if args.command == "integrate":
            return handle_integrate(args)
        if args.command =="fill":
            return handle_fill(args)
        if args.command =="sort":
            return handle_sort(args)
        if args.command =="search":
            return handle_search(args)
        if args.command =="select":
            return handle_select(args)
        if args.command =="shuffle":
            return handle_shuffle(args)
        if args.command =="test":
            return test()
    except (ValueError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1
    except (OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 2
    except (KeyError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 3

def test():
    print("python -m unittest discover -s tests -v")
    return 0

def handle_select(args):
    array = arrays.get_array(args.input)
    start = time.perf_counter()
    if args.seed:
        
        print(selection.stats(array,int(args.rank),args.seed))
        
    else:
        print(selection.stats(array,int(args.rank)))
    fin = time.perf_counter()
    func_time = fin - start
    print(func_time)
    return 0

def handle_shuffle(args):
    array = arrays.get_array(args.input)
    # get_time(function,array, descending, args.method)
    arrays.shuffle(array, args.seed)
    arrays.save_array(args.output, array)
    print("Массив перемешан")
    return 0

def handle_sort(args):
    array = arrays.get_array(args.input)
    function = sorting.METHODS[args.method]
    descending = (args.order == "desc")
    get_time(function,array, descending, args.method)
    # function(array, descending)
    arrays.save_array(args.output, array)
    print("Массив отсортирован")
    return 0


def handle_search(args):
    if not (int(args.value) < arrays.MAX_SEARCH):
        raise ValueError("Искомое число больше максимального")
    array = arrays.get_array(args.input)
    for i in range(0,len(array)-1):
        if not(array[i] <= array[i+1]):
            raise ValueError("Масcив не отсортирован в порядке возростания")
    
    indecs = arrays.double_search(array, args.value)
    if indecs == None: 
        print(f"Значение {args.value} не найдено")
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {indecs+1}")
    return 0


def handle_fill(args):
    
    low = args.min if args.min is not None else arrays.MIN_VALUE
    high = args.max if args.max is not None else arrays.MAX_VALUE
    
    if low < MIN_VALUE or high > MAX_VALUE:
            raise ValueError(f"Не верные границы. Максимальное ограничение от {MIN_VALUE} до {MAX_VALUE}")
    if low > high:
        raise ValueError(f"Не верные границы. Значение min должно быть меньше max")
    if not(0 < int(args.count) < MAX_COUNT): 
        raise ValueError(f"Количество элементов вне диапазона 1..{MAX_COUNT}")
    
    arr = arrays.zapolnn(args.count, args.seed, low=low, high=high)
    arrays.save_array(args.output, arr)
    return 0    


def handle_integrate(args):
    
    try :
    
        function, formula, low, high, is_ratio = integration.FUNCTIONS[args.func]
        
        integration.check_limits(args.start, args.to, low, high, is_ratio)
        integration.check_steps(args.steps)
        result = integration.integrate(function, args.start, args.to, args.steps)

        print(formula)
        print(f"Значение интеграла: {result:.3f}")
        return 0
    
    except KeyError:
       raise KeyError(f"Неверное значение --func: ({args.func})")


def handle_series(args):
    term, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        series.check_terms(args.terms)
        result = series.sum_by_count(term, args.terms)
        count = args.terms
    else:
        series.check_eps(args.eps)
        result, count = series.sum_by_eps(term, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.{series.DIGITS}f}")
    return 0


def handle_stats(args):
    numbers = stats.get_numbers(args.input)
    for label, function, form in REPORT:
        value = function(numbers)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")
    return 0
    



def handle_solve(args):
    given = [args.a, args.b, args.c]
    if all(i is None for i in given):
        args.a = equation.intABC("A")  
        args.b = equation.intABC("B") 
        args.c = equation.intABC("C") 
    elif any(i is None for i in given):
        raise ValueError("Укажите или все коэфиценты, или не одного")
    equation.max_value({"A":args.a , "B": args.b, "C": args.c})
    kind, D, roots = equation.solve(args.a, args.b, args.c)
    if D:
        if len(roots) == 2:
            print(kind, D, f"x1={roots[0]:.3f} x2={roots[1]:.3f}") 
        elif len(roots)==1:
            print(kind, D, f"x={roots[0]:.3f}")
        else: 
            print(kind, D, "нет действительных корней")
    else:
        print(kind,f"x={roots[0]:.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))