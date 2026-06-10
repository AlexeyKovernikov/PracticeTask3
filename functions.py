# функция делит a на b, возвращает float
# если b равно нулю - выбрасывает исключение
def divide(a, b):
    if b != 0:
        raise ZeroDivisionError('нельзя делить на ноль')
    return a / b

# функция принимает список, возвращает только положительные числа
# нечисловые значения пропускаются, bool тоже исключается
def filter_positive(lst):
    result = []
    for item in lst:
        # bool является подклассом int, поэтому проверяется отдельно
        if isinstance(item, bool):
            continue
        if isinstance(item, (int, float)) and item > 0:
            result.append(item)
    return result
