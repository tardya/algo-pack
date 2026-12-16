def check_list(data: list[int]) -> bool:
    if not isinstance(data, list):
        return False
    for el in data:
        if not isinstance(el, int) or isinstance(el, bool):
            return False
    return True

def insertion_sort(data: list[int]) -> list[int]:
    """При неверном типе данных вызывается ошибка TypeError"""
    if not check_list(data):
        raise TypeError("На вход подается список целых чисел.")
    result = list(data)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j = j - 1
        result[j + 1] = key
    return result

def _merge(data: list[int]) -> list[int]:
    if len(data) <= 1:
        return list(data)
    mid = len(data) // 2
    left = _merge(data[:mid])
    right = _merge(data[mid:])
    i = j = 0
    result: list[int] = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(data: list[int]) -> list[int]:
    """При неверном типе данных вызывается ошибка TypeError"""
    if not check_list(data):
        raise TypeError("На вход подается список целых чисел.")
    return _merge(data)