def sum_negative_between_max_min(arr):
    if len(arr) < 2:
        return 0  # Если массив слишком мал, возвращаем 0

    max_index = arr.index(max(arr))
    min_index = arr.index(min(arr))

    # Убедимся, что max_index меньше min_index
    start_index = min(max_index, min_index) + 1
    end_index = max(max_index, min_index)
    
    # Считаем сумму отрицательных элементов
    negative_sum = sum(x for x in arr[start_index:end_index] if x < 0)
    
    return negative_sum

# Пример использования
A = [-1, 2, -3, 4, -5, 6, -7]
result = sum_negative_between_max_min(A)
print("Сумма отрицательных элементов между максимальным и минимальным:", result)