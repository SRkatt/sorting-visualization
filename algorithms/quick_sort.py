from utils.file_handler import read_numbers

def quick_sort_with_steps(numbers):
    """
    Быстрая сортировка с сохранением шагов
    Возвращает историю шагов для визуализации
    """
    n = len(numbers)
    arr = numbers.copy()
    history = []
    
    # Сохраняем начальное состояние
    history.append({
        'array': arr.copy(),
        'pivot': None,
        'left': None,
        'right': None,
        'partitioning': None,
        'description': 'Начальное состояние'
    })
    
    def quicksort(low, high):
        nonlocal arr, history
        
        if low < high:
            # Выбираем опорный элемент (последний элемент)
            pivot_index = high
            pivot_value = arr[pivot_index]
            
            # Сохраняем выбор опорного элемента
            history.append({
                'array': arr.copy(),
                'pivot': pivot_index,
                'left': low,
                'right': high,
                'partitioning': None,
                'description': f'Выбран опорный элемент {pivot_value} на позиции {pivot_index}'
            })
            
            # Разбиение массива
            i = low - 1
            
            for j in range(low, high):
                # Сохраняем сравнение с опорным элементом
                history.append({
                    'array': arr.copy(),
                    'pivot': pivot_index,
                    'left': low,
                    'right': high,
                    'partitioning': [j, pivot_index],
                    'description': f'Сравнение элементов {arr[j]} и {pivot_value}'
                })
                
                if arr[j] <= pivot_value:
                    i += 1
                    if i != j:
                        # Обмен элементов
                        arr[i], arr[j] = arr[j], arr[i]
                        
                        # Сохраняем обмен
                        history.append({
                            'array': arr.copy(),
                            'pivot': pivot_index,
                            'left': low,
                            'right': high,
                            'partitioning': [i, j],
                            'description': f'Обмен элементов {arr[i]} и {arr[j]}'
                        })
            
            # Помещаем опорный элемент на правильную позицию
            if i + 1 != pivot_index:
                arr[i + 1], arr[pivot_index] = arr[pivot_index], arr[i + 1]
                
                # Сохраняем финальное размещение опорного элемента
                history.append({
                    'array': arr.copy(),
                    'pivot': i + 1,
                    'left': low,
                    'right': high,
                    'partitioning': [i + 1, pivot_index],
                    'description': f'Опорный элемент {pivot_value} помещен на позицию {i + 1}'
                })
            
            pivot_pos = i + 1
            
            # Сохраняем результат разбиения
            history.append({
                'array': arr.copy(),
                'pivot': pivot_pos,
                'left': low,
                'right': high,
                'partitioning': [low, high],
                'description': f'Разбиение завершено. Опорный элемент на позиции {pivot_pos}'
            })
            
            # Рекурсивно сортируем левую и правую части
            quicksort(low, pivot_pos - 1)
            quicksort(pivot_pos + 1, high)
    
    # Запускаем быструю сортировку
    quicksort(0, n - 1)
    
    # Финальное состояние
    history.append({
        'array': arr.copy(),
        'pivot': None,
        'left': None,
        'right': None,
        'partitioning': None,
        'description': 'Сортировка завершена'
    })
    
    return history, arr

# Функция для прямого вызова из main.py
def quick_sort_file(filename):
    """Быстрая сортировка с чтением из файла"""
    numbers = read_numbers(filename)
    if not numbers:
        return None, None
    return quick_sort_with_steps(numbers)
